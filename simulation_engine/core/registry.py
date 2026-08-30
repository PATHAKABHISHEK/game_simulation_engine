from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable

from simulation_engine.core.entity import Entity


@dataclass
class EntityRegistry:
    entities: dict[str, Entity] = field(default_factory=dict)

    def add(self, entity: Entity) -> Entity:
        self.entities[entity.id] = entity
        return entity

    def remove(self, entity_id: str) -> bool:
        return self.entities.pop(entity_id, None) is not None

    def get(self, entity_id: str) -> Entity | None:
        return self.entities.get(entity_id)

    def exists(self, entity_id: str) -> bool:
        return entity_id in self.entities

    def get_by_type(self, entity_type: str) -> list[Entity]:
        return [entity for entity in self.entities.values() if entity.entity_type == entity_type]

    def all(self) -> Iterable[Entity]:
        return self.entities.values()
