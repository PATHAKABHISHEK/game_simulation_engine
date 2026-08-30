from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field

from simulation_engine.events.event import Event


@dataclass
class EventQueue:
    events: deque[Event] = field(default_factory=deque)

    def add(self, event: Event) -> Event:
        self.events.append(event)
        return event

    def pop(self) -> Event | None:
        return self.events.popleft() if self.events else None

    def get_pending(self) -> list[Event]:
        return list(self.events)

    def clear(self) -> None:
        self.events.clear()
