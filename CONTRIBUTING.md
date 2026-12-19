# Contributing to AgentOps HQ

When changing governance rules, demonstrate both an allowed operation and one that should be denied. Use a fresh local database for each case.

## Reproduce the change

Follow the [installation guide](README.md) with CPython 3.11. The bundled wheels target Linux x86-64. Prepare a matching wheelhouse on other platforms before running the offline install.

```sh
pytest -q --cov=agentops_hq --cov-report=term-missing --cov-fail-under=90
python verification/check_security.py
```

## What to include in a pull request

Include the expected policy decision and the audit record that explains it. For replay changes, show that processing the same event twice leaves the final state consistent.

Start from a new branch off `main`. Keep the change focused and include a regression case for any bug fix. Describe what you ran and which checks you skipped. Use synthetic examples and remove credentials, local paths and customer data from logs before sharing them.
