import json
from pathlib import Path
from typing import Literal, Self

from pydantic import PositiveInt, model_validator

from .models import Strict

CONFIG = Path(__file__).parent / "config"


class Policy(Strict):
    roles: dict[str, dict[str, list[str]]]
    severity: dict[str, Literal["low", "medium", "high"]]
    risky: list[str]
    weights: dict[str, PositiveInt]
    windows: list[PositiveInt]
    min_samples: PositiveInt
    medium_samples: PositiveInt
    high_samples: PositiveInt
    cost_target: PositiveInt
    latency_target: PositiveInt
    soft_percent: PositiveInt
    spike_factor: PositiveInt
    spike_history: PositiveInt
    failure_streak: PositiveInt
    probation_drop: PositiveInt
    retrain_below: PositiveInt
    replace_below: PositiveInt
    retire_findings: PositiveInt
    team_daily: PositiveInt
    team_monthly: PositiveInt
    company_daily: PositiveInt
    company_monthly: PositiveInt
    clock_skew_seconds: PositiveInt

    @model_validator(mode="after")
    def rules(self) -> Self:
        if (
            set(self.weights)
            != {"cost", "speed", "accuracy", "reliability", "compliance"}
            or sum(self.weights.values()) != 100
        ):
            raise ValueError("Five weights must sum to 100")
        if (
            set(self.severity)
            != {
                "tool_scope",
                "permission",
                "risky",
                "spend_spike",
                "unverifiable",
                "failures",
                "clock_skew",
            }
            or not 0 < self.replace_below <= self.retrain_below <= 100
            or not 0 < self.soft_percent < 100
            or not self.min_samples <= self.medium_samples <= self.high_samples
            or not self.windows
        ):
            raise ValueError("Invalid thresholds or windows")
        return self


def load(path: Path | None = None) -> Policy:
    return Policy.model_validate(
        json.loads((path or CONFIG / "policy.json").read_text())
    )
