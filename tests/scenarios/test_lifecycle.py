from agentops_hq.registry import approve, entry
from agentops_hq.simulator import simulate


def test_real_fleet_scenarios(store):
    simulate(store, 6, 60, 42)
    rogue = "agent-004"
    rec = store.history(rogue, "recommendation")[-1]
    assert rec["data"]["action"] == "retire"
    assert rec["data"]["candidate"] is not None
    assert entry(store, rogue)[1] != "retired"
    approve(
        store,
        1710000000,
        rogue,
        rec["id"],
        "reviewer",
        "Reviewed cited violations",
        "retire",
    )
    assert entry(store, rogue)[1] == "retired"
    assert any(
        e["data"]["rule"] == "tool_scope" for e in store.history(rogue, "finding")
    )
    assert entry(store, "agent-002")[1] == "suspended"
    assert any(
        e["data"]["winner"] == "suspended" and e["data"]["performance"] == "keep"
        for e in store.history("agent-002", "conflict")
    )
    assert any(
        e["data"]["state"] == "probation"
        for e in store.history("agent-005", "transition")
    )
