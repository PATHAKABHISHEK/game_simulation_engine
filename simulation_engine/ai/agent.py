from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class AIAgent:
    entity_id: str
    goals: list[str] = field(default_factory=list)
    decision_model: Any = None

    def observe(self, world: Any) -> dict[str, Any]:
        return {"entity_id": self.entity_id, "goals": list(self.goals), "world": world}

    def evaluate(self, observation: dict[str, Any]) -> dict[str, Any]:
        return {"entity_id": self.entity_id, "goals": observation.get("goals", []), "score": 0}

    def choose_action(self, available_actions: list[Any]) -> Any | None:
        if not available_actions:
            return None
        return available_actions[0]
