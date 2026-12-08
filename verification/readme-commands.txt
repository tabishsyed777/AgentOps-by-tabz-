+ python3.11 -m venv .venv
+ . .venv/bin/activate
++ deactivate nondestructive
++ '[' -n '' ']'
++ '[' -n '' ']'
++ hash -r
++ '[' -n '' ']'
++ unset VIRTUAL_ENV
++ unset VIRTUAL_ENV_PROMPT
++ '[' '!' nondestructive = nondestructive ']'
++ VIRTUAL_ENV=<verification-root>/.venv
++ export VIRTUAL_ENV
++ _OLD_VIRTUAL_PATH=<verification-root>/bin:/opt/codex/runtimes/codex-primary-runtime/dependencies/bin/override:/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin:/opt/codex/runtimes/codex-primary-runtime/dependencies/node/bin:/opt/codex/runtimes/codex-primary-runtime/dependencies/bin:/opt/codex/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:<runtime>
++ PATH=<verification-root>/.venv/bin:<verification-root>/bin:/opt/codex/runtimes/codex-primary-runtime/dependencies/bin/override:/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin:/opt/codex/runtimes/codex-primary-runtime/dependencies/node/bin:/opt/codex/runtimes/codex-primary-runtime/dependencies/bin:/opt/codex/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:<runtime>
++ export PATH
++ '[' -n '' ']'
++ '[' -z '' ']'
++ _OLD_VIRTUAL_PS1=
++ PS1='(.venv) '
++ export PS1
++ VIRTUAL_ENV_PROMPT='(.venv) '
++ export VIRTUAL_ENV_PROMPT
++ hash -r
+ python -m pip install --no-index --find-links wheelhouse -r requirements-dev.txt
Looking in links: wheelhouse
Processing ./wheelhouse/annotated_types-0.8.0-py3-none-any.whl (from -r <verification-root>/requirements.txt (line 1))
Processing ./wheelhouse/click-8.1.8-py3-none-any.whl (from -r <verification-root>/requirements.txt (line 2))
Processing ./wheelhouse/markdown_it_py-4.3.0-py3-none-any.whl (from -r <verification-root>/requirements.txt (line 3))
Processing ./wheelhouse/mdurl-0.1.2-py3-none-any.whl (from -r <verification-root>/requirements.txt (line 4))
Processing ./wheelhouse/pydantic-2.10.6-py3-none-any.whl (from -r <verification-root>/requirements.txt (line 5))
Processing ./wheelhouse/pydantic_core-2.27.2-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.whl (from -r <verification-root>/requirements.txt (line 6))
Processing ./wheelhouse/pygments-2.21.0-py3-none-any.whl (from -r <verification-root>/requirements.txt (line 7))
Processing ./wheelhouse/rich-15.0.0-py3-none-any.whl (from -r <verification-root>/requirements.txt (line 8))
Processing ./wheelhouse/setuptools-75.8.0-py3-none-any.whl (from -r <verification-root>/requirements.txt (line 9))
Processing ./wheelhouse/shellingham-1.5.4-py2.py3-none-any.whl (from -r <verification-root>/requirements.txt (line 10))
Processing ./wheelhouse/typer-0.15.2-py3-none-any.whl (from -r <verification-root>/requirements.txt (line 11))
Processing ./wheelhouse/typing_extensions-4.16.0-py3-none-any.whl (from -r <verification-root>/requirements.txt (line 12))
Processing ./wheelhouse/wheel-0.45.1-py3-none-any.whl (from -r <verification-root>/requirements.txt (line 13))
Processing ./wheelhouse/black-25.1.0-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.manylinux_2_28_x86_64.whl (from -r requirements-dev.txt (line 2))
Processing ./wheelhouse/coverage-7.18.0-cp311-cp311-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl (from -r requirements-dev.txt (line 3))
Processing ./wheelhouse/iniconfig-2.3.1-py3-none-any.whl (from -r requirements-dev.txt (line 4))
Processing ./wheelhouse/mypy-1.15.0-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.manylinux_2_28_x86_64.whl (from -r requirements-dev.txt (line 5))
Processing ./wheelhouse/mypy_extensions-1.2.0-py3-none-any.whl (from -r requirements-dev.txt (line 6))
Processing ./wheelhouse/packaging-26.4-py3-none-any.whl (from -r requirements-dev.txt (line 7))
Processing ./wheelhouse/pathspec-1.1.1-py3-none-any.whl (from -r requirements-dev.txt (line 8))
Processing ./wheelhouse/platformdirs-4.14.9-py3-none-any.whl (from -r requirements-dev.txt (line 9))
Processing ./wheelhouse/pluggy-1.7.0-py3-none-any.whl (from -r requirements-dev.txt (line 10))
Processing ./wheelhouse/pytest-8.3.5-py3-none-any.whl (from -r requirements-dev.txt (line 11))
Processing ./wheelhouse/pytest_cov-6.0.0-py3-none-any.whl (from -r requirements-dev.txt (line 12))
Processing ./wheelhouse/ruff-0.9.10-py3-none-manylinux_2_17_x86_64.manylinux2014_x86_64.whl (from -r requirements-dev.txt (line 13))
Installing collected packages: wheel, typing-extensions, shellingham, setuptools, ruff, pygments, pluggy, platformdirs, pathspec, packaging, mypy-extensions, mdurl, iniconfig, coverage, click, annotated-types, pytest, pydantic-core, mypy, markdown-it-py, black, rich, pytest-cov, pydantic, typer
  Attempting uninstall: setuptools
    Found existing installation: setuptools 79.0.1
    Uninstalling setuptools-79.0.1:
      Successfully uninstalled setuptools-79.0.1

Successfully installed annotated-types-0.8.0 black-25.1.0 click-8.1.8 coverage-7.18.0 iniconfig-2.3.1 markdown-it-py-4.3.0 mdurl-0.1.2 mypy-1.15.0 mypy-extensions-1.2.0 packaging-26.4 pathspec-1.1.1 platformdirs-4.14.9 pluggy-1.7.0 pydantic-2.10.6 pydantic-core-2.27.2 pygments-2.21.0 pytest-8.3.5 pytest-cov-6.0.0 rich-15.0.0 ruff-0.9.10 setuptools-75.8.0 shellingham-1.5.4 typer-0.15.2 typing-extensions-4.16.0 wheel-0.45.1
+ python -m pip install --no-index --no-build-isolation --no-deps .
Processing ./.
  Preparing metadata (pyproject.toml): started
  Preparing metadata (pyproject.toml): finished with status 'done'
Building wheels for collected packages: agentops-hq
  Building wheel for agentops-hq (pyproject.toml): started
  Building wheel for agentops-hq (pyproject.toml): finished with status 'done'
  Created wheel for agentops-hq: filename=agentops_hq-0.1.0-py3-none-any.whl size=19605 sha256=3c4bda55161e15d6f59253c081896572725bf44947d4271d372e3231280507b0
  Stored in directory: <temporary-build-directory>
Successfully built agentops-hq
Installing collected packages: agentops-hq
Successfully installed agentops-hq-0.1.0
+ mkdir -p run
+ agentops demo run/fleet.sqlite --agents 36 --days 60 --seed 42
{"event": "demo_complete", "message": "36 agents, 60 days, seed 42"}
+ agentops report run/fleet.sqlite --md
# AgentOps HQ fleet report

Chain head: `a0465ffba262718e27650b53202635ad3d511ca215e38e08cc2697ec298bad01`

| Agent | State (event) | Recommendation (event) | Findings |
|---|---|---|---|
| agent-000 | active (#5) | keep (#9414) | 2 |
| agent-001 | active (#6) | keep (#9415) | 1 |
| agent-002 | suspended (#1488) | probation (#9416) | 3 |
| agent-003 | probation (#9419) | probation (#9418) | 33 |
| agent-004 | active (#9) | retire (#9420) | 82 |
| agent-005 | probation (#5549) | probation (#9421) | 15 |
| agent-006 | active (#11) | keep (#9422) | 0 |
| agent-007 | active (#14) | keep (#9423) | 2 |
| agent-008 | suspended (#1505) | probation (#9424) | 3 |
| agent-009 | active (#16) | retrain/tune (#9426) | 44 |
| agent-010 | active (#17) | retire (#9427) | 81 |
| agent-011 | probation (#5557) | probation (#9428) | 14 |
| agent-012 | active (#19) | keep (#9429) | 3 |
| agent-013 | active (#20) | keep (#9430) | 2 |
| agent-014 | suspended (#1522) | probation (#9431) | 2 |
| agent-015 | active (#24) | replace (#9433) | 35 |
| agent-016 | active (#25) | retire (#9434) | 84 |
| agent-017 | probation (#5565) | probation (#9435) | 20 |
| agent-018 | active (#27) | keep (#9436) | 4 |
| agent-019 | active (#28) | keep (#9437) | 1 |
| agent-020 | suspended (#1539) | probation (#9438) | 2 |
| agent-021 | active (#32) | retrain/tune (#9440) | 34 |
| agent-022 | active (#33) | retire (#9441) | 81 |
| agent-023 | probation (#5573) | probation (#9442) | 14 |
| agent-024 | active (#35) | keep (#9443) | 2 |
| agent-025 | active (#36) | keep (#9444) | 1 |
| agent-026 | suspended (#1556) | probation (#9445) | 2 |
| agent-027 | active (#38) | retrain/tune (#9447) | 33 |
| agent-028 | active (#41) | retire (#9448) | 83 |
| agent-029 | probation (#5581) | probation (#9449) | 15 |
| agent-030 | active (#43) | keep (#9450) | 3 |
| agent-031 | active (#44) | keep (#9451) | 2 |
| agent-032 | suspended (#1573) | probation (#9452) | 2 |
| agent-033 | active (#46) | replace (#9454) | 38 |
| agent-034 | active (#47) | retire (#9455) | 81 |
| agent-035 | probation (#5589) | probation (#9456) | 13 |

+ agentops report run/fleet.sqlite --output run/fleet.json
+ agentops replay run/fleet.sqlite agent-002
+ agentops verify run/fleet.sqlite
a0465ffba262718e27650b53202635ad3d511ca215e38e08cc2697ec298bad01
+ unset PYTHONPATH
+ python -m pip download --only-binary=:all: -r requirements-dev.txt -d wheelhouse
Collecting annotated-types==0.8.0 (from -r <verification-root>/requirements.txt (line 1))
  File was already downloaded <verification-root>/wheelhouse/annotated_types-0.8.0-py3-none-any.whl
Collecting click==8.1.8 (from -r <verification-root>/requirements.txt (line 2))
  File was already downloaded <verification-root>/wheelhouse/click-8.1.8-py3-none-any.whl
Collecting markdown-it-py==4.3.0 (from -r <verification-root>/requirements.txt (line 3))
  File was already downloaded <verification-root>/wheelhouse/markdown_it_py-4.3.0-py3-none-any.whl
Collecting mdurl==0.1.2 (from -r <verification-root>/requirements.txt (line 4))
  File was already downloaded <verification-root>/wheelhouse/mdurl-0.1.2-py3-none-any.whl
Collecting pydantic==2.10.6 (from -r <verification-root>/requirements.txt (line 5))
  File was already downloaded <verification-root>/wheelhouse/pydantic-2.10.6-py3-none-any.whl
Collecting pydantic-core==2.27.2 (from -r <verification-root>/requirements.txt (line 6))
  File was already downloaded <verification-root>/wheelhouse/pydantic_core-2.27.2-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.whl
Collecting pygments==2.21.0 (from -r <verification-root>/requirements.txt (line 7))
  File was already downloaded <verification-root>/wheelhouse/pygments-2.21.0-py3-none-any.whl
Collecting rich==15.0.0 (from -r <verification-root>/requirements.txt (line 8))
  File was already downloaded <verification-root>/wheelhouse/rich-15.0.0-py3-none-any.whl
Collecting setuptools==75.8.0 (from -r <verification-root>/requirements.txt (line 9))
  File was already downloaded <verification-root>/wheelhouse/setuptools-75.8.0-py3-none-any.whl
Collecting shellingham==1.5.4 (from -r <verification-root>/requirements.txt (line 10))
  File was already downloaded <verification-root>/wheelhouse/shellingham-1.5.4-py2.py3-none-any.whl
Collecting typer==0.15.2 (from -r <verification-root>/requirements.txt (line 11))
  File was already downloaded <verification-root>/wheelhouse/typer-0.15.2-py3-none-any.whl
Collecting typing-extensions==4.16.0 (from -r <verification-root>/requirements.txt (line 12))
  File was already downloaded <verification-root>/wheelhouse/typing_extensions-4.16.0-py3-none-any.whl
Collecting wheel==0.45.1 (from -r <verification-root>/requirements.txt (line 13))
  File was already downloaded <verification-root>/wheelhouse/wheel-0.45.1-py3-none-any.whl
Collecting black==25.1.0 (from -r requirements-dev.txt (line 2))
  File was already downloaded <verification-root>/wheelhouse/black-25.1.0-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.manylinux_2_28_x86_64.whl
Collecting coverage==7.18.0 (from -r requirements-dev.txt (line 3))
  File was already downloaded <verification-root>/wheelhouse/coverage-7.18.0-cp311-cp311-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl
Collecting iniconfig==2.3.1 (from -r requirements-dev.txt (line 4))
  File was already downloaded <verification-root>/wheelhouse/iniconfig-2.3.1-py3-none-any.whl
Collecting mypy==1.15.0 (from -r requirements-dev.txt (line 5))
  File was already downloaded <verification-root>/wheelhouse/mypy-1.15.0-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.manylinux_2_28_x86_64.whl
Collecting mypy-extensions==1.2.0 (from -r requirements-dev.txt (line 6))
  File was already downloaded <verification-root>/wheelhouse/mypy_extensions-1.2.0-py3-none-any.whl
Collecting packaging==26.4 (from -r requirements-dev.txt (line 7))
  File was already downloaded <verification-root>/wheelhouse/packaging-26.4-py3-none-any.whl
Collecting pathspec==1.1.1 (from -r requirements-dev.txt (line 8))
  File was already downloaded <verification-root>/wheelhouse/pathspec-1.1.1-py3-none-any.whl
Collecting platformdirs==4.14.9 (from -r requirements-dev.txt (line 9))
  File was already downloaded <verification-root>/wheelhouse/platformdirs-4.14.9-py3-none-any.whl
Collecting pluggy==1.7.0 (from -r requirements-dev.txt (line 10))
  File was already downloaded <verification-root>/wheelhouse/pluggy-1.7.0-py3-none-any.whl
Collecting pytest==8.3.5 (from -r requirements-dev.txt (line 11))
  File was already downloaded <verification-root>/wheelhouse/pytest-8.3.5-py3-none-any.whl
Collecting pytest-cov==6.0.0 (from -r requirements-dev.txt (line 12))
  File was already downloaded <verification-root>/wheelhouse/pytest_cov-6.0.0-py3-none-any.whl
Collecting ruff==0.9.10 (from -r requirements-dev.txt (line 13))
  File was already downloaded <verification-root>/wheelhouse/ruff-0.9.10-py3-none-manylinux_2_17_x86_64.manylinux2014_x86_64.whl
Successfully downloaded annotated-types click markdown-it-py mdurl pydantic pydantic-core pygments rich setuptools shellingham typer typing-extensions wheel black coverage iniconfig mypy mypy-extensions packaging pathspec platformdirs pluggy pytest pytest-cov ruff
+ export PYTHONPATH=<verification-root>/guard
+ PYTHONPATH=<verification-root>/guard
+ agentops --help
                                                                                
 Usage: agentops [OPTIONS] COMMAND [ARGS]...                                    
                                                                                
 Offline agent fleet governance                                                 
                                                                                
╭─ Options ────────────────────────────────────────────────────────────────────╮
│ --install-completion          Install completion for the current shell.      │
│ --show-completion             Show completion for the current shell, to copy │
│                               it or customize the installation.              │
│ --help                        Show this message and exit.                    │
╰──────────────────────────────────────────────────────────────────────────────╯
╭─ Commands ───────────────────────────────────────────────────────────────────╮
│ demo                                                                         │
│ report                                                                       │
│ replay                                                                       │
│ verify                                                                       │
│ onboard                                                                      │
│ decide                                                                       │
│ credit                                                                       │
│ tick                                                                         │
╰──────────────────────────────────────────────────────────────────────────────╯

+ agentops onboard --help
                                                                                
 Usage: agentops onboard [OPTIONS] DB REQUEST TS                                
                                                                                
╭─ Arguments ──────────────────────────────────────────────────────────────────╮
│ *    db           PATH     [default: None] [required]                        │
│ *    request      PATH     [default: None] [required]                        │
│ *    ts           INTEGER  [default: None] [required]                        │
╰──────────────────────────────────────────────────────────────────────────────╯
╭─ Options ────────────────────────────────────────────────────────────────────╮
│ --policy        PATH  [default: None]                                        │
│ --help                Show this message and exit.                            │
╰──────────────────────────────────────────────────────────────────────────────╯

+ agentops decide --help
                                                                                
 Usage: agentops decide [OPTIONS] DB AGENT TARGET ACTOR REASON TS               
                                                                                
╭─ Arguments ──────────────────────────────────────────────────────────────────╮
│ *    db          PATH     [default: None] [required]                         │
│ *    agent       TEXT     [default: None] [required]                         │
│ *    target      INTEGER  [default: None] [required]                         │
│ *    actor       TEXT     [default: None] [required]                         │
│ *    reason      TEXT     [default: None] [required]                         │
│ *    ts          INTEGER  [default: None] [required]                         │
╰──────────────────────────────────────────────────────────────────────────────╯
╭─ Options ────────────────────────────────────────────────────────────────────╮
│ --retire    --no-retire      [default: no-retire]                            │
│ --help                       Show this message and exit.                     │
╰──────────────────────────────────────────────────────────────────────────────╯

+ agentops credit --help
                                                                                
 Usage: agentops credit [OPTIONS] DB AGENT AMOUNT EXPIRY ACTOR REASON TS        
                                                                                
╭─ Arguments ──────────────────────────────────────────────────────────────────╮
│ *    db          PATH     [default: None] [required]                         │
│ *    agent       TEXT     [default: None] [required]                         │
│ *    amount      INTEGER  [default: None] [required]                         │
│ *    expiry      INTEGER  [default: None] [required]                         │
│ *    actor       TEXT     [default: None] [required]                         │
│ *    reason      TEXT     [default: None] [required]                         │
│ *    ts          INTEGER  [default: None] [required]                         │
╰──────────────────────────────────────────────────────────────────────────────╯
╭─ Options ────────────────────────────────────────────────────────────────────╮
│ --help          Show this message and exit.                                  │
╰──────────────────────────────────────────────────────────────────────────────╯

+ agentops tick --help
                                                                                
 Usage: agentops tick [OPTIONS] DB TS                                           
                                                                                
╭─ Arguments ──────────────────────────────────────────────────────────────────╮
│ *    db      PATH     [default: None] [required]                             │
│ *    ts      INTEGER  [default: None] [required]                             │
╰──────────────────────────────────────────────────────────────────────────────╯
╭─ Options ────────────────────────────────────────────────────────────────────╮
│ --help          Show this message and exit.                                  │
╰──────────────────────────────────────────────────────────────────────────────╯

+ ruff check src tests
All checks passed!
+ black --check src tests
All done! ✨ 🍰 ✨
22 files would be left unchanged.
+ mypy src
Success: no issues found in 17 source files
+ pytest -q --cov=agentops_hq --cov-report=term-missing --cov-fail-under=90
..................                                                       [100%]

---------- coverage: platform linux, python 3.11.18-final-0 ----------
Name                                    Stmts   Miss  Cover   Missing
---------------------------------------------------------------------
src/agentops_hq/__init__.py                 0      0   100%
src/agentops_hq/adapters.py                 3      0   100%
src/agentops_hq/agents/__init__.py          0      0   100%
src/agentops_hq/agents/auditor.py          37      0   100%
src/agentops_hq/agents/budget.py           81      1    99%   48
src/agentops_hq/agents/onboarding.py       23      1    96%   11
src/agentops_hq/agents/performance.py      29      0   100%
src/agentops_hq/agents/retirement.py       37      2    95%   45, 52
src/agentops_hq/cli.py                     70      0   100%
src/agentops_hq/logging_config.py           4      0   100%
src/agentops_hq/models.py                  26      0   100%
src/agentops_hq/orchestrator.py            22      0   100%
src/agentops_hq/policy.py                  39      0   100%
src/agentops_hq/registry.py                26      1    96%   21
src/agentops_hq/reporting.py               25      0   100%
src/agentops_hq/simulator.py               52      0   100%
src/agentops_hq/storage.py                 57      0   100%
---------------------------------------------------------------------
TOTAL                                     531      5    99%

Required test coverage of 90% reached. Total coverage: 99.06%
18 passed in 8.04s
+ python verification/check_security.py
PASS: inspected 17 source modules for eval/exec and unsafe serialization imports; checked source, tests and examples for secret and personal-path patterns.
