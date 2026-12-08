from typing import Literal

from .models import Agent
from .storage import Store


def entry(s: Store, agent: str) -> tuple[Agent, str, int]:
    row = s.db.execute(
        "SELECT spec,state,origin FROM agents WHERE id=?", (agent,)
    ).fetchone()
    if not row:
        raise ValueError("Unknown agent")
    return Agent.model_validate_json(row[0]), row[1], row[2]


def transition(
    s: Store, ts: int, agent: str, state: str, reason: str, evidence: list[int]
) -> int:
    _, old, _ = entry(s, agent)
    if old == "retired":
        raise ValueError("Retired agent is terminal")
    event = s.append(
        ts,
        agent,
        "transition",
        dict(previous=old, state=state, reason=reason, evidence=evidence),
    )
    s.db.execute("UPDATE agents SET state=? WHERE id=?", (state, agent))
    return event


def approve(
    s: Store,
    ts: int,
    agent: str,
    target: int,
    actor: str,
    reason: str,
    action: Literal["activate", "retire"],
) -> int:
    if not actor.strip() or not reason.strip():
        raise ValueError("Actor and reason required")
    with s.write():
        _, state, origin = entry(s, agent)
        recs = s.history(agent, "recommendation")
        valid = (action == "activate" and state == "pending" and target == origin) or (
            action == "retire"
            and bool(recs)
            and recs[-1]["id"] == target
            and recs[-1]["data"]["action"] == "retire"
        )
        if not valid:
            raise ValueError("Decision does not match approval")
        evidence = s.append(
            ts,
            agent,
            "approval",
            dict(actor=actor, reason=reason, action=action, evidence=[target]),
        )
        return transition(
            s,
            ts,
            agent,
            "active" if action == "activate" else "retired",
            reason,
            [evidence],
        )
