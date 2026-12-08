"""Narrow, offline source checks for release verification."""

import ast
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
paths = sorted((root / "src").rglob("*.py"))
patterns = [
    r"(?:AKIA|ASIA)[A-Z0-9]{16}",
    r"sk-[A-Za-z0-9_-]{20,}",
    r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
    r"(?:/Users/|/home/|/workspace/scratch/)[A-Za-z0-9_-]+",
    r"""(?i)(?:api_key|password|secret)\s*[:=]\s*["'][^"']{8,}""",
]
errors = []
for path in paths:
    for node in ast.walk(ast.parse(path.read_text())):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id in {"eval", "exec"}
        ):
            errors.append(str(path.relative_to(root)))
        if isinstance(node, ast.Import) and any(
            n.name in {"pickle", "dill", "cloudpickle"} for n in node.names
        ):
            errors.append(str(path.relative_to(root)))
        if isinstance(node, ast.ImportFrom) and node.module in {
            "pickle",
            "dill",
            "cloudpickle",
        }:
            errors.append(str(path.relative_to(root)))
for name in ["src", "tests", "examples"]:
    for path in (root / name).rglob("*"):
        if path.suffix in {".py", ".json", ".toml", ".sql", ".md"} and any(
            re.search(p, path.read_text()) for p in patterns
        ):
            errors.append(str(path.relative_to(root)))
if errors:
    raise SystemExit("Review flagged files: " + ", ".join(errors))
print(
    f"PASS: inspected {len(paths)} source modules for eval/exec and unsafe serialization imports; checked source, tests and examples for secret and personal-path patterns."
)
