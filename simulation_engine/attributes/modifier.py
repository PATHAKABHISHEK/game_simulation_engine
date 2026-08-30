from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Modifier:
    id: str
    value: float
    source: str
    duration: int = 1

    def tick(self) -> None:
        if self.duration > 0:
            self.duration -= 1

    def __repr__(self) -> str:
        return f"Modifier(id={self.id!r}, value={self.value!r}, source={self.source!r}, duration={self.duration!r})"
