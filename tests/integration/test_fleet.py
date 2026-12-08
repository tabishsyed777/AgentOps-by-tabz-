import json

from agentops_hq.reporting import report
from agentops_hq.simulator import simulate
from agentops_hq.storage import Store


def test_fleet_end_to_end_and_restart(store, tmp_path):
    simulate(store, 36, 60, 42)
    data = report(store)
    assert len(data["agents"]) == 36
    for event_id, kind, raw in store.db.execute("SELECT id,kind,data FROM events"):
        if kind in ("finding", "recommendation", "transition", "conflict"):
            refs = json.loads(raw)["evidence"]
            assert refs and all(0 < i < event_id for i in refs)
    for agent in data["agents"]:
        replayed_state = None
        for event in store.history(agent["id"]):
            if event["kind"] in ("registered", "transition"):
                replayed_state = event["data"]["state"]
        assert replayed_state == agent["state"]
    other = Store(tmp_path / "fleet.sqlite")
    assert report(other) == data
    other.db.close()


def test_seed_repeats(store, tmp_path):
    other = Store(tmp_path / "other.sqlite")
    for s in [store, other]:
        simulate(s, 6, 15, 9)
    assert report(other) == report(store)
    assert list(
        map(tuple, store.db.execute("SELECT * FROM events ORDER BY id"))
    ) == list(map(tuple, other.db.execute("SELECT * FROM events ORDER BY id")))
    other.db.close()
