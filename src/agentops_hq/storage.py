import hashlib
import json
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterator

from .policy import Policy, load


def canonical(value: object) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(value: object) -> str:
    return hashlib.sha256(canonical(value).encode()).hexdigest()


class Store:
    def __init__(self, path: Path, policy: Policy | None = None):
        self.db = sqlite3.connect(path, isolation_level=None, timeout=15)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.executescript(Path(__file__).with_name("schema.sql").read_text())
        with self.write():
            row = self.db.execute("SELECT data FROM events WHERE id=1").fetchone()
            self.policy = (
                Policy.model_validate_json(row[0]) if row else policy or load()
            )
            if policy and policy != self.policy:
                raise ValueError("Database belongs to a different policy")
            if not row:
                self.append(0, "", "policy", self.policy.model_dump())

    @contextmanager
    def write(self) -> Iterator[None]:
        self.db.execute("BEGIN IMMEDIATE")
        try:
            yield
            self.db.commit()
        except BaseException:
            self.db.rollback()
            raise

    def append(self, ts: int, agent: str, kind: str, data: dict[str, Any]) -> int:
        if (
            not self.db.in_transaction
            or type(ts) is not int
            or ts < 0
            or not kind
            or not isinstance(data, dict)
        ):
            raise ValueError("Invalid event or missing transaction")
        last = self.db.execute(
            "SELECT id,digest FROM events ORDER BY id DESC LIMIT 1"
        ).fetchone()
        seq, prev = (last[0] + 1, last[1]) if last else (1, "0" * 64)
        fields = [seq, ts, agent, kind, canonical(data), prev]
        self.db.execute(
            "INSERT INTO events VALUES(?,?,?,?,?,?,?)", [*fields, digest(fields)]
        )
        return int(seq)

    def history(self, agent: str, kind: str | None = None) -> list[dict[str, Any]]:
        sql = "SELECT id,ts,kind,data FROM events WHERE agent=?"
        params = [agent]
        if kind:
            sql += " AND kind=?"
            params.append(kind)
        return [
            dict(id=r[0], ts=r[1], kind=r[2], data=json.loads(r[3]))
            for r in self.db.execute(sql + " ORDER BY id", params)
        ]

    def verify(self, expected: str | None = None) -> str:
        prev = "0" * 64
        for seq, row in enumerate(
            self.db.execute("SELECT * FROM events ORDER BY id"), 1
        ):
            if row[0] != seq or row[5] != prev or digest(list(row)[:6]) != row[6]:
                raise ValueError(f"Broken chain at event {seq}")
            prev = row[6]
        if expected and prev != expected:
            raise ValueError("Unexpected chain head")
        return prev
