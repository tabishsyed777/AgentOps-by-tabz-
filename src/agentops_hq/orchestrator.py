from .agents.auditor import audit
from .agents.performance import score_windows
from .agents.retirement import recommend
from .registry import entry, transition
from .storage import Store


def review(s: Store, ts: int) -> None:
    with s.write():
        work = {}
        for (agent,) in s.db.execute(
            "SELECT id FROM agents WHERE state IN ('active','probation','suspended') ORDER BY id"
        ).fetchall():
            if s.db.execute(
                "INSERT OR IGNORE INTO ticks VALUES(?,?)", (agent, ts)
            ).rowcount:
                audit(s, ts, agent)
                work[agent] = score_windows(s, ts, agent)
        for agent, refs in work.items():
            action, rec = recommend(s, ts, agent, refs)
            _, state, _ = entry(s, agent)
            if state == "suspended":
                changes = s.history(agent, "transition")
                scores = [e for e in s.history(agent, "score") if e["id"] in refs]
                good = next(
                    (
                        e
                        for e in scores
                        if e["data"]["score"] is not None
                        and e["data"]["score"] >= s.policy.retrain_below
                    ),
                    None,
                )
                s.append(
                    ts,
                    agent,
                    "conflict",
                    dict(
                        safety="suspended",
                        recommendation=action,
                        performance="keep" if good else "no keep signal",
                        winner="suspended",
                        evidence=[changes[-1]["id"], rec]
                        + ([good["id"]] if good else []),
                    ),
                )
            elif action == "probation" and state == "active":
                transition(s, ts, agent, "probation", "Probation recommendation", [rec])
