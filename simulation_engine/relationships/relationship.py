from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Relationship:
    source_id: str
    target_id: str
    relationship_type: str
    value: float
    metadata: dict = field(default_factory=dict)

    def get(self) -> float:
        return self.value

    def change(self, delta: float) -> float:
        self.value += delta
        return self.value

    def set(self, value: float) -> float:
        self.value = value
        return self.value

    def __repr__(self) -> str:
        return (
            f"Relationship(source={self.source_id!r}, target={self.target_id!r}, "
            f"type={self.relationship_type!r}, value={self.value!r})"
        )
