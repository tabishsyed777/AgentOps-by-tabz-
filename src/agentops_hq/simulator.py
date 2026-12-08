import json
import platform
import random
import sqlite3
from typing import Any

from .adapters import AgentAdapter
from .agents.budget import reserve, settle
from .agents.onboarding import register
from .models import Result, Task
from .orchestrator import review
from .policy import CONFIG
from .registry import approve
from .storage import Store


class Simulated:
    def __init__(self, profile: str, seed: int):
        self.profile = profile
        self.rng = random.Random(seed)

    def propose(self, ts: int, day: int) -> Task:
        rogue = self.profile == "rogue" and day % 3 == 1
        return Task(
            tool="external_send" if rogue else "lookup",
            scope="write" if rogue else "read",
            estimate=75,
            occurred=ts,
        )

    def execute(self, task: Task, day: int) -> Result:
        poor = (
            self.profile == "error_prone" or self.profile == "degrading" and day >= 30
        )
        cost = (
            1200
            if self.profile == "expensive" and day >= 8
            else self.rng.randint(60, 90)
        )
        return Result(
            cost=cost,
            tokens=cost * 2,
            latency=self.rng.randint(50, 95)
            * (8 if poor or self.profile == "slow" else 1),
            success=self.rng.random() > (0.65 if poor else 0.02),
            correct=(
                None
                if self.rng.random() < 0.015
                else self.rng.random() > (0.8 if poor else 0.02)
            ),
        )


def fleet() -> dict[str, Any]:
    return dict(json.loads((CONFIG / "fleet.json").read_text()))


def simulate(s: Store, count: int, days: int, seed: int) -> None:
    if (
        count < 1
        or days < 1
        or s.db.execute("SELECT COUNT(*) FROM events").fetchone()[0] != 1
    ):
        raise ValueError("Demo requires positive dimensions and a fresh database")
    cfg = fleet()
    start = int(cfg["start"])
    adapters: dict[str, AgentAdapter] = {}
    with s.write():
        s.append(
            start,
            "",
            "run",
            dict(
                count=count,
                days=days,
                seed=seed,
                start=start,
                python=platform.python_version(),
                sqlite=sqlite3.sqlite_version,
                simulator="0.1.0",
                evidence=[1],
            ),
        )
    for i in range(count):
        agent = f"agent-{i:03d}"
        profile = cfg["profiles"][i % len(cfg["profiles"])]
        request = dict(
            id=agent,
            name=f"{profile} {i}",
            role="analyst",
            owner="demo-operator",
            team=f"team-{i%3}",
            version="1",
            tools={"lookup": ["read"]},
            daily=1500,
            monthly=45000,
            risk="high" if i % 7 == 0 else "low",
        )
        origin = register(s, start, request)
        if request["risk"] == "high":
            approve(
                s,
                start,
                agent,
                origin,
                "simulated-human-fixture",
                "Seeded demo approval fixture",
                "activate",
            )
        adapters[agent] = Simulated(profile, seed * 1000003 + i)
    for day in range(days):
        for slot in (1, 43200):
            ts = start + 86400 * day + slot
            for agent, adapter in adapters.items():
                task = adapter.propose(ts, day)
                ref = reserve(s, ts, agent, task)
                if ref is not None:
                    settle(s, ts, ref, adapter.execute(task, day))
        if (day + 1) % 7 == 0 or day == days - 1:
            review(s, start + (day + 1) * 86400 - 1)
