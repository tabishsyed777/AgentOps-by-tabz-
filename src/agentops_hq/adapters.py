from typing import Protocol

from .models import Result, Task


class AgentAdapter(Protocol):
    def propose(self, ts: int, day: int) -> Task: ...
    def execute(self, task: Task, day: int) -> Result: ...
