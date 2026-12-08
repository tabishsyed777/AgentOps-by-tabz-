from ..registry import entry
from ..storage import Store


def recommend(s: Store, ts: int, agent: str, refs: list[int]) -> tuple[str, int]:
    a, _, _ = entry(s, agent)
    scores = [
        e
        for e in s.history(agent, "score")
        if e["id"] in refs and e["data"]["score"] is not None
    ]
    findings = [
        e for e in s.history(agent, "finding") if e["data"]["severity"] == "high"
    ]
    stops = s.history(agent, "budget_stop")
    evidence = [*refs, *[e["id"] for e in findings], *[e["id"] for e in stops]]
    score = scores[0]["data"]["score"] if scores else None
    if len(findings) >= s.policy.retire_findings:
        action, why = "retire", "Repeated high-severity findings require human review"
    elif findings or stops:
        action, why = "probation", "Review high-severity findings or budget stops"
    elif any(
        e["data"]["trend"] is not None
        and e["data"]["trend"] <= -s.policy.probation_drop
        for e in scores
    ):
        action, why = "probation", "Score fell beyond the configured trend threshold"
    elif score is None:
        action, why = "defer", "Insufficient scored observations"
    elif score < s.policy.replace_below:
        action, why = "replace", "Score below replacement threshold"
    elif score < s.policy.retrain_below:
        action, why = "retrain/tune", "Score below tuning threshold"
    else:
        action, why = "keep", "Score within target and no safety escalation"
    candidate = None
    if action in ("replace", "retire"):
        for row in s.db.execute(
            "SELECT id FROM agents WHERE state='active' AND id!=? ORDER BY id", (agent,)
        ):
            b, _, origin = entry(s, row[0])
            if b.role != a.role or any(
                not set(v) <= set(b.tools.get(k, [])) for k, v in a.tools.items()
            ):
                continue
            from .budget import limits

            if any(
                cap - used < s.policy.cost_target
                for _, _, cap, used in limits(s, b, ts)
            ):
                continue
            eligible = [
                e
                for e in s.history(b.id, "score")
                if e["data"]["end"] == ts
                and e["data"]["score"] is not None
                and e["data"]["score"] >= s.policy.retrain_below
            ]
            if (
                eligible
                and not s.history(b.id, "budget_stop")
                and not any(
                    e["data"]["severity"] == "high" for e in s.history(b.id, "finding")
                )
            ):
                candidate = b.id
                evidence.extend([origin, eligible[0]["id"]])
                break
    return action, s.append(
        ts,
        agent,
        "recommendation",
        dict(action=action, explanation=why, candidate=candidate, evidence=evidence),
    )
