from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from simulation_engine.attributes.modifier import Modifier


@dataclass
class Attribute:
    name: str
    base_value: float
    min_value: float | None = None
    max_value: float | None = None
    modifiers: list[Modifier] = field(default_factory=list)

    def get_value(self) -> float:
        total = self.base_value
        for modifier in self.modifiers:
            total += modifier.value
        if self.min_value is not None:
            total = max(self.min_value, total)
        if self.max_value is not None:
            total = min(self.max_value, total)
        return total

    def set_value(self, value: float) -> float:
        self.base_value = value
        return self.get_value()

    def change_value(self, delta: float) -> float:
        self.base_value += delta
        return self.get_value()

    def add_modifier(self, modifier: Modifier) -> Modifier:
        self.modifiers.append(modifier)
        return modifier

    def __repr__(self) -> str:
        return f"Attribute(name={self.name!r}, value={self.get_value()!r})"
