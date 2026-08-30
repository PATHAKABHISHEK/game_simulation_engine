from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Action:
    id: str
    actor_id: str
    action_type: str
    target_id: str | None = None
    parameters: dict[str, Any] = field(default_factory=dict)

    def __repr__(self) -> str:
        return (
            f"Action(id={self.id!r}, actor={self.actor_id!r}, type={self.action_type!r}, "
            f"target={self.target_id!r})"
        )
