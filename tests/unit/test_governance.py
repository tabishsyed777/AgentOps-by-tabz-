import json
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

import pytest

from agentops_hq.agents.auditor import audit, replay
from agentops_hq.agents.budget import override, reserve, settle
from agentops_hq.agents.onboarding import register
from agentops_hq.agents.performance import measure
from agentops_hq.models import Result, Task
from agentops_hq.orchestrator import review
from agentops_hq.policy import Policy, load
from agentops_hq.registry import approve, entry
from agentops_hq.reporting import markdown, report
from agentops_hq.storage import Store


def task(amount=1, **kw):
    return Task.model_validate(
        dict(tool="lookup", scope="read", estimate=amount, occurred=2) | kw
    )


def result(amount=1, **kw):
    return Result.model_validate(
        dict(cost=amount, tokens=2, latency=9, success=True, correct=True) | kw
    )


def test_registration_and_approval(store, request_data):
    for edits in [
        dict(tools={"delete": ["write"]}),
        dict(daily=-1),
        dict(role="unknown"),
    ]:
        with pytest.raises(ValueError):
            register(store, 1, request_data | edits)
    ref = register(store, 1, request_data | dict(risk="high"))
    with pytest.raises(ValueError, match="Duplicate"):
        register(store, 1, request_data)
    assert reserve(store, 2, "alpha", task()) is None
    for target, actor in [(ref + 100, "human"), (ref, " ")]:
        with pytest.raises(ValueError):
            approve(store, 2, "alpha", target, actor, "reason", "activate")
    approve(store, 3, "alpha", ref, "operator", "reviewed", "activate")
    assert entry(store, "alpha")[1] == "active"
    assert len(store.history("alpha", "rejected")) == 4
    with pytest.raises(ValueError):
        entry(store, "unknown")


def test_budget_and_override(active):
    ref = reserve(active, 2, "alpha", task(80))
    assert active.history("alpha", "warning")
    settle(active, 2, ref, result(100))
    assert entry(active, "alpha")[1] == "suspended"
    with pytest.raises(ValueError):
        settle(active, 3, ref, result())
    for amount, end, reason in [(-1, 8, "ok"), (1, 2, "ok"), (10, 8, "")]:
        with pytest.raises(ValueError):
            override(active, 3, "alpha", amount, end, "user", reason)
    override(active, 3, "alpha", 30, 9, "operator", "temporary credit")
    assert reserve(active, 4, "alpha", task(10))
    assert reserve(active, 10, "alpha", task(1)) is None


@pytest.mark.parametrize("invalid", [float("nan"), float("inf"), -1, True, 0.5])
def test_cost_validation(invalid):
    with pytest.raises(ValueError):
        result(invalid)
    with pytest.raises(ValueError):
        task(invalid)


def test_audit_and_samples(active):
    for cost in [1, 1, 1, 1, 1, 10]:
        ref = reserve(active, 2, "alpha", task())
        settle(active, 2, ref, result(cost, success=False, correct=None))
    ref = reserve(active, 2, "alpha", task(occurred=10000))
    settle(active, 2, ref, result())
    for kw in [dict(scope="write"), dict(tool="payment")]:
        assert reserve(active, 2, "alpha", task(**kw)) is None
    with active.write():
        assert audit(active, 3, "alpha")
        assert not audit(active, 3, "alpha")
    items = active.history("alpha", "finding")
    assert {x["data"]["rule"] for x in items} == {
        "permission",
        "risky",
        "tool_scope",
        "spend_spike",
        "failures",
        "unverifiable",
        "clock_skew",
    }
    metrics = measure(active, replay(active, "alpha"), 3, 1)
    assert metrics["confidence"] == "insufficient" and metrics["score"] is None
    assert metrics["inputs"]["runs"] == 6 and metrics["inputs"]["graded"] == 0


def test_tamper_and_rollback(active):
    old = active.verify()
    with pytest.raises(ValueError):
        with active.write():
            active.append(2, "alpha", "test", {"bad": float("nan")})
    assert active.verify(old) == old
    with pytest.raises(ValueError):
        active.append(1, "alpha", "", {})
    with pytest.raises(sqlite3.IntegrityError):
        active.db.execute("UPDATE events SET ts=42 WHERE id=1")
    active.db.execute("DROP TRIGGER immutable_update")
    active.db.execute("UPDATE events SET ts=42 WHERE id=1")
    with pytest.raises(ValueError, match="event 1"):
        active.verify()


def test_empty_and_policy(store, tmp_path):
    assert report(store)["agents"] == []
    assert "Chain head" in markdown(report(store))
    assert measure(store, [], 1, 1)["score"] is None
    with pytest.raises(ValueError):
        store.verify("wrong")
    cfg = load().model_dump()
    p = tmp_path / "rules.json"
    p.write_text(json.dumps(cfg))
    assert load(p) == store.policy
    for patch in [dict(weights={"speed": 100}), dict(soft_percent=120)]:
        with pytest.raises(ValueError):
            Policy.model_validate(cfg | patch)
    with pytest.raises(ValueError):
        Store(
            tmp_path / "fleet.sqlite", Policy.model_validate(cfg | dict(cost_target=1))
        )


def test_competing_reservations(active, tmp_path):
    barrier = Barrier(2)

    def worker(_):
        s = Store(tmp_path / "fleet.sqlite")
        try:
            barrier.wait(timeout=10)
            return reserve(s, 2, "alpha", task(60))
        finally:
            s.db.close()

    with ThreadPoolExecutor(2) as pool:
        refs = list(pool.map(worker, range(2)))
    assert sum(r is not None for r in refs) == 1
    assert active.db.execute("SELECT SUM(amount) FROM reservations").fetchone()[0] == 60
    assert entry(active, "alpha")[1] == "suspended"
    active.verify()


@pytest.mark.parametrize("scope", ["team", "company"])
def test_parent_cap(tmp_path, request_data, scope):
    cfg = Policy.model_validate(load().model_dump() | {scope + "_daily": 90})
    s = Store(tmp_path / "parent.sqlite", cfg)
    register(s, 1, request_data)
    register(s, 1, request_data | dict(id="beta"))
    reserve(s, 2, "alpha", task(60))
    assert reserve(s, 2, "beta", task(40)) is None
    assert all(entry(s, a)[1] == "suspended" for a in ["alpha", "beta"])
    s.db.close()


def test_review_idempotent(active):
    review(active, 2)
    head = active.verify()
    review(active, 2)
    assert active.verify() == head
    assert active.history("alpha", "recommendation")[-1]["data"]["action"] == "defer"


def test_score_formula_window_and_thresholds(store, request_data):
    register(store, 1, request_data | dict(daily=100000, monthly=1000000))
    for i in range(10):
        ref = reserve(store, 2, "alpha", task())
        settle(store, 2, ref, result(200, latency=400, success=i < 8, correct=i < 9))
    for _ in range(10):
        reserve(store, 2, "alpha", task(scope="write"))
    hist = store.history("alpha")
    score = measure(store, hist, 2, 1)
    assert score["components"] == dict(
        accuracy=90, cost=50, speed=25, reliability=80, compliance=50
    )
    assert score["score"] == 64.25 and score["confidence"] == "low"
    assert len(score["evidence"]) == 30
    assert measure(store, hist, 86402, 1)["score"] is None
    assert measure(store, hist, 86402, 7)["score"] == 64.25


def test_expected_head_detects_tail_truncation(active):
    head = active.verify()
    active.db.execute("DROP TRIGGER immutable_delete")
    with active.write():
        active.append(2, "alpha", "maintenance", {})
    checkpoint = active.verify()
    assert checkpoint != head
    active.db.execute("DELETE FROM events WHERE kind='maintenance'")
    assert active.verify() == head
    with pytest.raises(ValueError, match="Unexpected chain head"):
        active.verify(checkpoint)
