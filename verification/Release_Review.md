# AgentOps HQ release review

**Approval pending.** Verified in CPython 3.11.18 on Linux x86-64. The 36-agent, 60-day run with seed 42 produced 9,456 events. The final registry contained 23 active agents, seven on probation and six suspended. No agent was automatically retired.

| Gate | Result | Evidence |
|---|---|---|
| Lint, format, static types | PASS | Ruff zero errors. Black found 22 files already formatted. Strict mypy found no issues in 17 source files. A supplemental Vulture 2.14 scan produced no findings at its 100% confidence setting. See static-checks.txt. |
| Unit tests and coverage | PASS | The combined suite passed 20 tests in 6.90s. Line coverage was 99.06% (526 of 531 statements). See tests.txt for module-level coverage and missing lines. |
| Full integration | PASS | The integration test onboarded and ran 36 agents for 60 logical days, checked evidence references, reopened the database and compared the complete report. It reconstructed each lifecycle state from events. |
| Required scenarios | PASS | Rogue tool attempt #203 produced high-severity finding #1051. Budget stop #1487 suspended agent-002 at #1488. Recommendation #5548 moved degrading agent-005 to probation at #5549. Conflict #2373 kept agent-002 suspended despite its favorable score #2167. |
| Edge cases | PASS | Tests exercised empty and insufficient data, malformed registration and event values, NaN/negative/infinite costs, duplicate IDs, reported clock skew, and two connections competing for a single budget. |
| Integrity | PASS | Normal SQL mutation was blocked. A test bypassed the trigger and altered a past event, then observed verification fail. Another test removed the final event and detected the mismatch against a saved chain head. |
| Reproducibility | PASS | Two separate full-size runs produced identical events, chain heads and complete reports. See reproducibility.txt. |
| Clean installation | PASS | Created a fresh virtual environment, installed pinned requirements from the supplied wheels using no-index, then built and installed the project. Python socket connections and DNS lookups were blocked for the offline workflow. |
| README execution | PASS | Executed every shell block, including source installation, CLI demo, reports, replay, help, lint, formatting, type checks, tests and source scan. readme-commands.txt captures that run. Two extra regression tests were then added and the suite rerun; tests.txt is the final output. |
| Security checks | PASS | Checked source for unsafe evaluation and pickle-family imports, scanned for secret/personal-path patterns, and exercised input validation and human decision gates. This is a bounded source and behavior check. |

## Scope and limitations

- Human identity is asserted by a trusted local CLI operator. Production deployments need identity verification and access control.
- Hashes protect the event sequence relative to a trusted head. A privileged party can rewrite the entire database or modify separate projection tables. Retain the expected chain head independently when integrity matters.
- Costs and ground truth are simulated. Estimates can understate actual spend; dispatch suspension applies once the overrun is observed. An interrupted adapter call can leave an outstanding reservation.
- Findings accumulate and keep influencing recommendations. A formal remediation and closure workflow is future work.
- The Linux wheelhouse was verified. A Mac requires wheels prepared for its Python version and architecture. Cross-platform determinism and high-volume production throughput were not measured.
- Policy settings are stored as event 1. Decisions, approvals, scores and evidence links are stored as event payloads. Registry, reservation and scheduler tables provide operational projections. This consolidates several of the proposed logical entities into one event store.
- CPU-only deterministic simulation applies. GPU, RL training, policy checkpoints and learning curves do not apply to this release. Database reopen and deterministic replay are verified instead.

The archive contains the exact source, examples, SQLite evidence database, tests, and installation wheels. The complete shipped file inventory follows.

## File tree

```text
agentops-hq/
  .gitignore
  LICENSE
  README.md
  examples/fleet-report.json
  examples/fleet-report.md
  examples/fleet.sqlite
  pyproject.toml
  requirements-dev.txt
  requirements.txt
  src/agentops_hq/__init__.py
  src/agentops_hq/adapters.py
  src/agentops_hq/agents/__init__.py
  src/agentops_hq/agents/auditor.py
  src/agentops_hq/agents/budget.py
  src/agentops_hq/agents/onboarding.py
  src/agentops_hq/agents/performance.py
  src/agentops_hq/agents/retirement.py
  src/agentops_hq/cli.py
  src/agentops_hq/config/fleet.json
  src/agentops_hq/config/policy.json
  src/agentops_hq/logging_config.py
  src/agentops_hq/models.py
  src/agentops_hq/orchestrator.py
  src/agentops_hq/policy.py
  src/agentops_hq/registry.py
  src/agentops_hq/reporting.py
  src/agentops_hq/schema.sql
  src/agentops_hq/simulator.py
  src/agentops_hq/storage.py
  tests/conftest.py
  tests/integration/test_fleet.py
  tests/scenarios/test_lifecycle.py
  tests/unit/test_cli.py
  tests/unit/test_governance.py
  verification/Release_Review.md
  verification/check_security.py
  verification/readme-commands.txt
  verification/reproducibility.txt
  verification/static-checks.txt
  verification/tests.txt
  verification/wheels.sha256
  wheelhouse/annotated_types-0.8.0-py3-none-any.whl
  wheelhouse/black-25.1.0-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.manylinux_2_28_x86_64.whl
  wheelhouse/click-8.1.8-py3-none-any.whl
  wheelhouse/coverage-7.18.0-cp311-cp311-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl
  wheelhouse/iniconfig-2.3.1-py3-none-any.whl
  wheelhouse/markdown_it_py-4.3.0-py3-none-any.whl
  wheelhouse/mdurl-0.1.2-py3-none-any.whl
  wheelhouse/mypy-1.15.0-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.manylinux_2_28_x86_64.whl
  wheelhouse/mypy_extensions-1.2.0-py3-none-any.whl
  wheelhouse/packaging-26.4-py3-none-any.whl
  wheelhouse/pathspec-1.1.1-py3-none-any.whl
  wheelhouse/platformdirs-4.14.9-py3-none-any.whl
  wheelhouse/pluggy-1.7.0-py3-none-any.whl
  wheelhouse/pydantic-2.10.6-py3-none-any.whl
  wheelhouse/pydantic_core-2.27.2-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.whl
  wheelhouse/pygments-2.21.0-py3-none-any.whl
  wheelhouse/pytest-8.3.5-py3-none-any.whl
  wheelhouse/pytest_cov-6.0.0-py3-none-any.whl
  wheelhouse/rich-15.0.0-py3-none-any.whl
  wheelhouse/ruff-0.9.10-py3-none-manylinux_2_17_x86_64.manylinux2014_x86_64.whl
  wheelhouse/setuptools-75.8.0-py3-none-any.whl
  wheelhouse/shellingham-1.5.4-py2.py3-none-any.whl
  wheelhouse/typer-0.15.2-py3-none-any.whl
  wheelhouse/typing_extensions-4.16.0-py3-none-any.whl
  wheelhouse/wheel-0.45.1-py3-none-any.whl
```
