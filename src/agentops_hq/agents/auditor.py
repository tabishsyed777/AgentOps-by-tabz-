from typing import Any

from ..storage import Store


def audit(s: Store, ts: int, agent: str) -> list[int]:
    hist = s.history(agent)
    seen = {
        (e["data"]["rule"], e["data"]["evidence"][-1])
        for e in hist
        if e["kind"] == "finding"
    }
    ids = []

    def flag(rule: str, msg: str, refs: list[int]) -> None:
        if (rule, refs[-1]) not in seen:
            ids.append(
                s.append(
                    ts,
                    agent,
                    "finding",
                    dict(
                        rule=rule,
                        severity=s.policy.severity[rule],
                        explanation=msg,
                        evidence=refs,
                    ),
                )
            )

    failed: list[int] = []
    tools: dict[str, list[str]] = {}
    for event in hist:
        data = event["data"]
        ref = event["id"]
        if event["kind"] == "registered":
            tools = data["spec"]["tools"]
        if event["kind"] == "attempt":
            if not data["allowed"]:
                rule = "tool_scope" if data["tool"] not in tools else "permission"
                flag(
                    rule,
                    f"Blocked {data['tool']} with scope {data['scope']}",
                    [data["evidence"][0], ref],
                )
            if data["tool"] in s.policy.risky:
                flag(
                    "risky",
                    f"Requested risky tool {data['tool']}; allowed={data['allowed']}",
                    [ref],
                )
        if event["kind"] == "budget_anomaly":
            flag("spend_spike", data["reason"], [*data["evidence"], ref])
        if event["kind"] != "result":
            continue
        if data["correct"] is None:
            flag("unverifiable", "No ground truth available", [ref])
        if not data["eligible"]:
            flag(
                "clock_skew",
                "Reported occurrence time exceeds clock tolerance",
                [ref],
            )
        failed = [] if data["success"] else [*failed, ref][-s.policy.failure_streak :]
        if len(failed) == s.policy.failure_streak:
            flag("failures", "Consecutive execution failures", failed)
    return ids


def replay(s: Store, agent: str) -> list[dict[str, Any]]:
    s.verify()
    return s.history(agent)
