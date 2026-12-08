from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, NonNegativeInt, PositiveInt


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class Agent(Strict):
    id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")
    name: str = Field(min_length=1)
    role: str = Field(min_length=1)
    owner: str = Field(min_length=1)
    team: str = Field(min_length=1)
    version: str = Field(min_length=1)
    tools: dict[str, list[str]]
    daily: PositiveInt
    monthly: PositiveInt
    risk: Literal["low", "medium", "high"]


class Task(Strict):
    tool: str
    scope: str
    estimate: NonNegativeInt
    occurred: NonNegativeInt


class Result(Strict):
    cost: NonNegativeInt
    tokens: NonNegativeInt
    latency: NonNegativeInt
    success: bool
    correct: bool | None
