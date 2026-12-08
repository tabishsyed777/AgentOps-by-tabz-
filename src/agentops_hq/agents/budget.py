import json
from datetime import datetime, timezone
from statistics import median

from ..models import Agent, Result, Task
from ..registry import entry, transition
from ..storage import Store


def periods(ts: int) -> tuple[str, str]:
    day = datetime.fromtimestamp(ts, timezone.utc).date().isoformat()
    return day, day[:7]


def limits(s: Store, a: Agent, ts: int) -> list[tuple[str, str, int, int]]:
    day, month = periods(ts)
    out = []
    for scope, clause, values, daily, monthly in [
        ("agent", "agent=?", [a.id], a.daily, a.monthly),
        ("team", "team=?", [a.team], s.policy.team_daily, s.policy.team_monthly),
        ("company", "1=1", [], s.policy.company_daily, s.policy.company_monthly),
    ]:
        for col, value, cap in [("day", day, daily), ("month", month, monthly)]:
            used = s.db.execute(
                f"SELECT COALESCE(SUM(amount),0) FROM reservations WHERE {clause} AND {col}=?",
                [*values, value],
            ).fetchone()[0]
            if scope == "agent":
                cap += sum(
                    h["data"]["amount"]
                    for h in s.history(a.id, "override")
                    if h["ts"] <= ts < h["data"]["expiry"]
                )
            out.append((scope, col, cap, used))
    return out


def enforce(
    s: Store, a: Agent, ts: int, extra: int, source: int, recorded: int | None = None
) -> bool:
    recorded = ts if recorded is None else recorded
    blocked = False
    for scope, col, cap, used in limits(s, a, ts):
        if used + extra < cap and used * 100 < cap * s.policy.soft_percent:
            continue
        hard = used >= cap or used + extra > cap
        if not hard and used * 100 < cap * s.policy.soft_percent:
            continue
        day, month = periods(ts)
        key = day if col == "day" else month
        cond, args = {
            "agent": ("agent=?", [a.id]),
            "team": ("team=?", [a.team]),
            "company": ("1=1", []),
        }[scope]
        evidence = [
            r[0]
            for r in s.db.execute(
                f"SELECT id FROM reservations WHERE {cond} AND {col}=? ORDER BY id",
                [*args, key],
            )
        ]
        why = f"{scope} {col} budget: {used} committed, {extra} requested, limit {cap}"
        eid = s.append(
            recorded,
            a.id,
            "budget_stop" if hard else "warning",
            dict(reason=why, evidence=sorted(set([source, *evidence])), scope=scope),
        )
        if hard:
            blocked = True
            for row in s.db.execute(
                "SELECT id,spec,state FROM agents ORDER BY id"
            ).fetchall():
                member = Agent.model_validate_json(row[1])
                if row[2] in ("active", "probation") and (
                    scope == "company"
                    or scope == "agent"
                    and member.id == a.id
                    or scope == "team"
                    and member.team == a.team
                ):
                    transition(s, recorded, member.id, "suspended", why, [eid])
    return blocked


def reserve(s: Store, ts: int, agent: str, task: Task) -> int | None:
    with s.write():
        a, state, origin = entry(s, agent)
        if state not in ("active", "probation"):
            return None
        allowed = task.scope in a.tools.get(task.tool, [])
        attempt = s.append(
            ts,
            agent,
            "attempt",
            dict(**task.model_dump(), allowed=allowed, evidence=[origin, 1]),
        )
        if not allowed or enforce(s, a, ts, task.estimate, attempt):
            return None
        day, month = periods(ts)
        s.db.execute(
            "INSERT INTO reservations VALUES(?,?,?,?,?,?,0,0)",
            (attempt, agent, a.team, day, month, task.estimate),
        )
        enforce(s, a, ts, 0, attempt)
        return attempt


def settle(s: Store, ts: int, ref: int, result: Result) -> int:
    with s.write():
        row = s.db.execute(
            "SELECT agent FROM reservations WHERE id=? AND settled=0", (ref,)
        ).fetchone()
        if not row:
            raise ValueError("Unknown or settled reservation")
        a, _, _ = entry(s, row[0])
        s.db.execute(
            "UPDATE reservations SET amount=?,tokens=?,settled=1 WHERE id=?",
            (result.cost, result.tokens, ref),
        )
        attempt = s.db.execute(
            "SELECT ts,data FROM events WHERE id=?", (ref,)
        ).fetchone()

        occurred = json.loads(attempt[1])["occurred"]
        eid = s.append(
            ts,
            a.id,
            "result",
            dict(
                **result.model_dump(),
                occurred=occurred,
                eligible=abs(occurred - attempt[0]) <= s.policy.clock_skew_seconds,
                evidence=[ref],
            ),
        )
        prior = s.db.execute(
            "SELECT id,data FROM events WHERE agent=? AND kind='result' AND id<? ORDER BY id DESC LIMIT ?",
            (a.id, eid, s.policy.spike_history),
        ).fetchall()
        if (
            len(prior) == s.policy.spike_history
            and result.cost
            > median(json.loads(r[1])["cost"] for r in prior) * s.policy.spike_factor
        ):
            s.append(
                ts,
                a.id,
                "budget_anomaly",
                dict(
                    reason="Cost exceeds historical median multiplier",
                    evidence=[r[0] for r in reversed(prior)] + [eid],
                ),
            )
        enforce(s, a, attempt[0], 0, eid, recorded=ts)
        return eid


def override(
    s: Store, ts: int, agent: str, amount: int, expiry: int, actor: str, reason: str
) -> int:
    if (
        type(amount) is not int
        or amount <= 0
        or expiry <= ts
        or not actor.strip()
        or not reason.strip()
    ):
        raise ValueError("Positive temporary credit, actor and reason required")
    with s.write():
        a, state, _ = entry(s, agent)
        if state != "suspended":
            raise ValueError("Override requires suspension")
        last = s.history(agent, "transition")[-1]["id"]
        eid = s.append(
            ts,
            agent,
            "override",
            dict(
                amount=amount,
                expiry=expiry,
                actor=actor,
                reason=reason,
                scope="agent",
                evidence=[last],
            ),
        )
        if all(used < cap for _, _, cap, used in limits(s, a, ts)):
            transition(s, ts, agent, "active", reason, [eid])
        return eid
