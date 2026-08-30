from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Decision:
    available_actions: list[Any] = field(default_factory=list)
    scores: dict[str, float] = field(default_factory=dict)
    selected_action: Any | None = None

    def choose(self) -> Any | None:
        if not self.available_actions:
            return None
        if self.selected_action is not None:
            return self.selected_action
        best_action = self.available_actions[0]
        best_score = self.scores.get(getattr(best_action, "id", ""), float("-inf"))
        for action in self.available_actions[1:]:
            score = self.scores.get(getattr(action, "id", ""), float("-inf"))
            if score > best_score:
                best_action = action
                best_score = score
        self.selected_action = best_action
        return best_action
