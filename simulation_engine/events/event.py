from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Event:
    id: str
    event_type: str
    turn: int
    actors: list[str] = field(default_factory=list)
    targets: list[str] = field(default_factory=list)
    data: dict[str, Any] = field(default_factory=dict)

    def __repr__(self) -> str:
        return f"Event(id={self.id!r}, type={self.event_type!r}, turn={self.turn!r})"
