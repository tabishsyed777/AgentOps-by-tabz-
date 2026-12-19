# AgentOps HQ — HR for AI agents

AgentOps HQ is an offline CLI for governing a fleet of agents. It registers agents with explicit permissions, reserves budget before dispatch, records what happened, evaluates outcomes, and makes evidence-backed lifecycle recommendations. Each decision refers to local event IDs. Only a human operator can approve high-risk registration or retire an agent.

## See a decision in the demo

Agent-002 exceeded its daily budget of 1,500 microdollars when two completed tasks brought its total to 2,400. Event **#1487** recorded the budget stop and **#1488** suspended the agent. At its next review, performance favored keeping it. Event **#2373** shows the orchestrator keeping the suspension in force. You can follow the same evidence in the bundled database.

[Demo fleet report](examples/fleet-report.md) · [Machine-readable results](examples/fleet-report.json) · [Verification and limitations](verification/Release_Review.md) · [Test output](verification/tests.txt)

## Architecture

```mermaid
flowchart TD
    Operator --> Onboarding
    Operator --> Approvals
    Onboarding --> Registry
    Approvals --> Registry
    Simulator --> Budget
    Registry --> Budget
    Budget -->|authorized reservation| AgentAdapter
    AgentAdapter -->|observed result| Budget
    Budget --> Events
    Events --> Auditor
    Events --> Performance
    Auditor --> Retirement
    Performance --> Retirement
    Retirement --> Orchestrator
    Orchestrator --> Registry
    Events --> Reports
```

SQLite stores a global hash chain, a registry projection, spend reservations and completed review ticks. Event 1 contains the validated JSON policy. New runs record the Python and SQLite versions, seed, simulator version and logical start time. Every event references its predecessor by hash. The first event's digest identifies the policy for the database. Scores and approvals retain links to the source decisions. Append, settlement and state changes use explicit transactions. A completed review at the same timestamp is idempotent.

## Install and demo

Use CPython 3.11 and a POSIX shell. From the unpacked project root, prepare a new directory for the demo database. The included wheelhouse targets CPython 3.11 on Linux x86-64. On macOS or another platform, populate a compatible wheelhouse once on a connected machine with the same platform and Python version; see the command below. After preparation, installation and execution work offline.

```sh
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install --no-index --find-links wheelhouse -r requirements-dev.txt
python -m pip install --no-index --no-build-isolation --no-deps .
mkdir -p run
agentops demo run/fleet.sqlite --agents 36 --days 60 --seed 42
agentops report run/fleet.sqlite --md
agentops report run/fleet.sqlite --output run/fleet.json
agentops replay run/fleet.sqlite agent-002 > run/agent-002.json
agentops verify run/fleet.sqlite
```

For the connected wheel-preparation step, use an empty wheelhouse directory on the destination platform. The command was exercised on Linux. Platform-specific dependencies on other systems may differ.

```sh
python -m pip download --only-binary=:all: -r requirements-dev.txt -d wheelhouse
```

On the verified Linux run, 36 agents produced 9,456 events over 60 simulated days. Final counts were 23 active, seven on probation and six suspended. The full test suite passed 20 tests with 99.06% line coverage. The example reports were generated from the 36-agent demo. The Markdown view shows the state and its source event separately from the latest recommendation. For example, an agent can be suspended while its recommendation is probation. Look up those IDs in its replay. The JSON report includes window scores, confidence, trends, the chain head, spend and reservation references. Use a new database path to repeat a simulation.

## Operator guide

- **onboard** takes a database, registration JSON file and logical Unix timestamp. Describe the agent's ID, name, role, owner, team, version, tool-to-scope mapping, daily/monthly budgets and risk tier. Use the optional policy file when initializing a database. It cannot replace the historical policy.
- **decide** requires the agent ID, target event ID, actor, reason and timestamp. Activation applies only to the matching pending registration. Retirement requires the latest retirement recommendation and an explicit retirement flag.
- **credit** grants expiring agent-level daily/monthly allowance to a suspended agent and records the actor and reason. Team and company limits still apply. Suspension persists until operator intervention, including when a budget period rolls over.
- **tick** runs a fleet review at an explicit logical timestamp. The simulator schedules weekly reviews plus a final review. Dispatch checks happen on every attempt. Operators should supply nondecreasing trusted timestamps.
- **replay** returns an ordered, hash-verified agent history. A cross-agent reference, such as a replacement candidate's score, points into the same global sequence. The expected-head option on **verify** checks a separately retained checkpoint.
- All command signatures and flags are available through CLI help.

```sh
agentops --help
agentops onboard --help
agentops decide --help
agentops credit --help
agentops tick --help
```

## Policy and evidence

The packaged JSON files define roles, allowed scopes, risk-sensitive tools, fleet profiles, thresholds, windows, budgets and weights. The policy is captured at database initialization. For a changed policy, start a new database. Built-in lifecycle invariants protect human approval and safety precedence.

Costs are integer USD microdollars. Tokens are recorded independently. Agent, team and company limits apply by UTC day and month of reservation. Actual costs can exceed estimates. Settlement records the full cost and prevents further dispatch at a hard limit. A crash between reservation and settlement leaves funds reserved for reconciliation. An external adapter must supply a reliable actual result and retain its reservation reference.

Default score weights are 30% synthetic accuracy, 20% cost, 15% speed, 20% reliability and 15% compliance. Accuracy is the fraction of graded outputs that are correct. Reliability is the fraction of completed runs reporting success. Compliance is the fraction of attempted actions permitted. Cost and latency each use the target divided by the observed mean, capped at 100%. Tiny samples produce no score. Confidence depends on sample size and is not a statistical interval. Trend is the point difference against the adjacent equal-length window. Historical findings and budget stops remain in the recommendation history. Probation permits closely monitored execution. A recommendation can be deferred for insufficient data.

## Verification

```sh
ruff check src tests
black --check src tests
mypy src
pytest -q --cov=agentops_hq --cov-report=term-missing --cov-fail-under=90
python verification/check_security.py
```

See the verification directory for captured output, scenario evidence, measured results and the final file inventory. The tests include a network guard, competing SQLite writers, timestamp skew, corrupt history, seed equality and a full lifecycle run. This release uses deterministic policies. There is no trained model, training reward or random-policy benchmark.

## Limitations

The trusted local operator controls the database and identities. The hash chain detects inconsistent event history; detecting a rewritten chain or truncated tail requires an independently retained head. It does not authenticate the operator or protect mutable projection tables against someone with database-file access. SQLite serializes writes. Audit and scoring read historical events into memory; large-fleet throughput has not been benchmarked. Simulator accuracy relies on synthetic ground truth. Runtime and seed are recorded because exact replay is scoped to the pinned environment. CLI approval fixtures are generated only inside the demo. Adapters outside this process require their own isolation, authorization, authentication and accounting. Production identity, adapter enforcement and crash reconciliation require additional deployment work.

## Roadmap only

Real LangChain, OpenAI and Anthropic adapters; web dashboard; Slack alerts; reinforcement-learning policy tuning for Budget and Retirement.

---

## Project Overview

| Attribute | Details |
| --- | --- |
| **Repository** | `AgentOps-by-tabz-` |
| **Status** | Active repository |
| **Files (tracked scope)** | 72 |
| **Primary Languages** | Python (23), SQL (1) |
| **Tests** | Included |
| **CI / Workflows** | Not configured |
| **License** | Present (`LICENSE`) |

## Repository Structure

| Path | Type | Files | Purpose |
| --- | --- | ---: | --- |
| `examples/` | Directory | 3 | Example inputs and usage demos |
| `src/` | Directory | 26 | Core source code |
| `tests/` | Directory | 5 | Automated test suite |
| `verification/` | Directory | 7 | Project directory |
| `wheelhouse/` | Directory | 25 | Project directory |
| `.gitignore` | File | 1 | Git ignore rules |
| `LICENSE` | File | 1 | License terms |
| `pyproject.toml` | File | 1 | Python project configuration and dependencies |
| `README.md` | File | 1 | Project documentation |
| `requirements-dev.txt` | File | 1 | Project file |
| `requirements.txt` | File | 1 | Python dependency manifest |

## Quick Reference Commands

| Task | Command |
| --- | --- |
| **Install (editable)** | `pip install -e .` |
| **Run tests** | `pytest` or `python3 -m unittest discover -s tests` |
