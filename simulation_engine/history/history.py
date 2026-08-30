from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class HistoryEntry:
    turn: int
    event: str
    description: str
    entities_involved: list[str] = field(default_factory=list)


@dataclass
class History:
    entries: list[HistoryEntry] = field(default_factory=list)

    def add(self, turn: int, event: str, description: str, entities_involved: list[str] | None = None) -> HistoryEntry:
        entry = HistoryEntry(
            turn=turn,
            event=event,
            description=description,
            entities_involved=entities_involved or [],
        )
        self.entries.append(entry)
        return entry
