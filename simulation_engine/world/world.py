from __future__ import annotations

from dataclasses import dataclass, field

from simulation_engine.core.registry import EntityRegistry
from simulation_engine.events.event_queue import EventQueue
from simulation_engine.relationships.relationship import Relationship


@dataclass
class World:
    registry: EntityRegistry = field(default_factory=EntityRegistry)
    relationships: dict[str, Relationship] = field(default_factory=dict)
    turn: int = 1
    event_queue: EventQueue = field(default_factory=EventQueue)
    state: dict[str, object] = field(default_factory=dict)

    def add_relationship(self, relationship: Relationship) -> Relationship:
        key = (relationship.source_id, relationship.target_id, relationship.relationship_type)
        self.relationships[str(key)] = relationship
        return relationship

    def get_relationship(self, source_id: str, target_id: str, relationship_type: str) -> Relationship | None:
        key = (source_id, target_id, relationship_type)
        return self.relationships.get(str(key))

    def add_event(self, event) -> object:
        return self.event_queue.add(event)
