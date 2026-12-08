from typing import Any

from pydantic import ValidationError

from ..models import Agent
from ..storage import Store


def register(s: Store, ts: int, request: dict[str, Any]) -> int:
    if not isinstance(request, dict):
        raise ValueError("Registration must be a JSON object")
    with s.write():
        try:
            a = Agent.model_validate(request)
            role = s.policy.roles.get(a.role)
            if role is None or any(
                tool not in role or not scopes or not set(scopes) <= set(role[tool])
                for tool, scopes in a.tools.items()
            ):
                raise ValueError("Requested permissions exceed role policy")
            if s.db.execute("SELECT 1 FROM agents WHERE id=?", (a.id,)).fetchone():
                raise ValueError("Duplicate agent ID")
        except (ValueError, ValidationError) as exc:
            reason = (
                str(exc)
                if not isinstance(exc, ValidationError)
                else "Invalid registration fields"
            )
            s.append(
                ts,
                str(request.get("id", "")),
                "rejected",
                dict(reason=reason, evidence=[1]),
            )
        else:
            state = "pending" if a.risk == "high" else "active"
            eid = s.append(
                ts,
                a.id,
                "registered",
                dict(spec=a.model_dump(), state=state, evidence=[1]),
            )
            s.db.execute(
                "INSERT INTO agents VALUES(?,?,?,?)",
                (a.id, a.model_dump_json(), state, eid),
            )
            return eid
    raise ValueError(reason)
