import json
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Literal

import typer

from .agents.auditor import replay
from .agents.budget import override
from .agents.onboarding import register
from .logging_config import log
from .orchestrator import review
from .policy import load
from .registry import approve
from .reporting import markdown, report
from .simulator import fleet, simulate
from .storage import Store

app = typer.Typer(help="Offline agent fleet governance")


@contextmanager
def opened(db: Path, policy: Path | None = None) -> Iterator[Store]:
    try:
        s = Store(db, load(policy) if policy else None)
        try:
            yield s
        finally:
            s.db.close()
    except (ValueError, OSError, sqlite3.Error) as exc:
        log("error", str(exc))
        raise typer.Exit(1) from exc


@app.command()
def demo(
    db: Path,
    agents: int = fleet()["agents"],
    days: int = fleet()["days"],
    seed: int = fleet()["seed"],
    policy: Path | None = None,
) -> None:
    with opened(db, policy) as s:
        simulate(s, agents, days, seed)
        log("demo_complete", f"{agents} agents, {days} days, seed {seed}")


@app.command("report")
def summary(db: Path, output: Path | None = None, md: bool = False) -> None:
    with opened(db) as s:
        data = report(s)
        content = markdown(data) if md else json.dumps(data, indent=2)
        if output:
            if output.resolve() == db.resolve() or (
                output.exists() and output.samefile(db)
            ):
                raise ValueError("Report output overlaps database")
            output.write_text(content)
        else:
            typer.echo(content)


@app.command("replay")
def history(db: Path, agent: str) -> None:
    with opened(db) as s:
        typer.echo(json.dumps(replay(s, agent), indent=2))


@app.command()
def verify(db: Path, expected: str | None = None) -> None:
    if not db.is_file():
        raise typer.BadParameter("Database does not exist")
    with opened(db) as s:
        typer.echo(s.verify(expected))


@app.command()
def onboard(db: Path, request: Path, ts: int, policy: Path | None = None) -> None:
    with opened(db, policy) as s:
        typer.echo(register(s, ts, json.loads(request.read_text())))


@app.command()
def decide(
    db: Path,
    agent: str,
    target: int,
    actor: str,
    reason: str,
    ts: int,
    retire: bool = False,
) -> None:
    action: Literal["activate", "retire"] = "retire" if retire else "activate"
    with opened(db) as s:
        typer.echo(approve(s, ts, agent, target, actor, reason, action))


@app.command()
def credit(
    db: Path, agent: str, amount: int, expiry: int, actor: str, reason: str, ts: int
) -> None:
    with opened(db) as s:
        typer.echo(override(s, ts, agent, amount, expiry, actor, reason))


@app.command()
def tick(db: Path, ts: int) -> None:
    with opened(db) as s:
        review(s, ts)
