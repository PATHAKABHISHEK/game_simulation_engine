from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable

from simulation_engine.rules.condition import Condition


@dataclass
class Rule:
    name: str
    conditions: list[Condition] = field(default_factory=list)
    outcome: str | Callable[[dict[str, Any]], Any] = ""

    def evaluate(self, context: dict[str, Any]) -> bool:
        return all(condition.evaluate(context) for condition in self.conditions)

    def execute(self, context: dict[str, Any]) -> Any:
        if not self.evaluate(context):
            return None
        if callable(self.outcome):
            return self.outcome(context)
        return self.outcome
