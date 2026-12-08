from typing import Any

from .registry import entry
from .storage import Store


def report(s: Store) -> dict[str, Any]:
    head = s.verify()
    agents = []
    for (agent,) in s.db.execute("SELECT id FROM agents ORDER BY id"):
        a, state, origin = entry(s, agent)
        hist = s.history(agent)
        decisions = [e for e in hist if e["kind"] == "recommendation"]
        scores = [e for e in hist if e["kind"] == "score"]
        transitions = [e for e in hist if e["kind"] == "transition"]
        agents.append(
            dict(
                id=agent,
                team=a.team,
                state=state,
                state_event=transitions[-1]["id"] if transitions else origin,
                score_events=[e["id"] for e in scores if e["ts"] == scores[-1]["ts"]],
                scores=[
                    dict(
                        event_id=e["id"],
                        days=e["data"]["days"],
                        score=e["data"]["score"],
                        confidence=e["data"]["confidence"],
                        trend=e["data"]["trend"],
                    )
                    for e in scores
                    if e["ts"] == scores[-1]["ts"]
                ],
                recommendation=decisions[-1] if decisions else None,
                findings=[e["id"] for e in hist if e["kind"] == "finding"],
            )
        )
    spend = {}
    for key in ["agent", "team", "company"]:
        expr = key if key != "company" else "'all'"
        spend[key] = [
            dict(r)
            for r in s.db.execute(
                f"SELECT {expr} AS scope,SUM(amount) AS microdollars,SUM(tokens) AS tokens,GROUP_CONCAT(id) AS reservation_ids FROM reservations WHERE settled=1 GROUP BY {expr} ORDER BY scope"
            )
        ]
    return dict(head=head, policy_event=1, agents=agents, spend=spend)


def markdown(data: dict[str, Any]) -> str:
    rows = [
        "# AgentOps HQ fleet report",
        "",
        f"Chain head: `{data['head']}`",
        "",
        "| Agent | State (event) | Recommendation (event) | Findings |",
        "|---|---|---|---|",
    ]
    for a in data["agents"]:
        r = a["recommendation"]
        rec = f"{r['data']['action']} (#{r['id']})" if r else "Pending review"
        rows.append(
            f"| {a['id']} | {a['state']} (#{a['state_event']}) | {rec} | {len(a['findings'])} |"
        )
    return "\n".join(rows) + "\n"
