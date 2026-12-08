from typing import Any

from ..storage import Store


def measure(
    s: Store, hist: list[dict[str, Any]], end: int, days: int
) -> dict[str, Any]:
    start = end - days * 86400
    results = [
        e
        for e in hist
        if e["kind"] == "result"
        and e["data"]["eligible"]
        and e["ts"] <= end
        and start < e["data"]["occurred"] <= end
    ]
    attempts = [
        e
        for e in hist
        if e["kind"] == "attempt"
        and e["ts"] <= end
        and abs(e["ts"] - e["data"]["occurred"]) <= s.policy.clock_skew_seconds
        and start < e["data"]["occurred"] <= end
    ]
    d = [e["data"] for e in results]
    labels = [r["correct"] for r in d if r["correct"] is not None]
    n = len(d)
    inputs = dict(
        correct=sum(labels),
        graded=len(labels),
        cost=sum(r["cost"] for r in d),
        latency=sum(r["latency"] for r in d),
        successful=sum(r["success"] for r in d),
        runs=n,
        allowed=sum(e["data"]["allowed"] for e in attempts),
        attempts=len(attempts),
    )
    evidence = sorted(e["id"] for e in [*results, *attempts])
    count = min(n, len(labels), len(attempts))
    components: dict[str, float] = {}
    score = None
    confidence = "insufficient"
    if count >= s.policy.min_samples:
        components = dict(
            accuracy=100 * inputs["correct"] / len(labels),
            cost=min(100, 100 * s.policy.cost_target * n / max(1, inputs["cost"])),
            speed=min(
                100, 100 * s.policy.latency_target * n / max(1, inputs["latency"])
            ),
            reliability=100 * inputs["successful"] / n,
            compliance=100 * inputs["allowed"] / len(attempts),
        )
        score = round(
            sum(v * s.policy.weights[k] / 100 for k, v in components.items()), 4
        )
        confidence = (
            "high"
            if count >= s.policy.high_samples
            else "medium" if count >= s.policy.medium_samples else "low"
        )
    return dict(
        start=start,
        end=end,
        inputs=inputs,
        components=components,
        score=score,
        confidence=confidence,
        evidence=evidence,
    )


def score_windows(s: Store, ts: int, agent: str) -> list[int]:
    hist = s.history(agent)
    refs = []
    for days in s.policy.windows:
        current = measure(s, hist, ts, days)
        past = measure(s, hist, ts - days * 86400, days)
        trend = (
            None
            if current["score"] is None or past["score"] is None
            else round(current["score"] - past["score"], 4)
        )
        refs.append(
            s.append(
                ts,
                agent,
                "score",
                dict(**current, days=days, trend=trend, previous=past, policy=1),
            )
        )
    return refs
