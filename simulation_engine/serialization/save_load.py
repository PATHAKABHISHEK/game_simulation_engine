from __future__ import annotations

import json
from typing import Any

from simulation_engine.world.world import World


class SaveManager:
    @staticmethod
    def save(world: World, file: str | Any) -> None:
        payload = {
            "turn": world.turn,
            "entities": [
                {
                    "id": entity.id,
                    "entity_type": entity.entity_type,
                    "name": entity.name,
                    "attributes": {
                        name: {
                            "base_value": attribute.base_value,
                            "min_value": attribute.min_value,
                            "max_value": attribute.max_value,
                            "modifiers": [
                                {
                                    "id": modifier.id,
                                    "value": modifier.value,
                                    "source": modifier.source,
                                    "duration": modifier.duration,
                                }
                                for modifier in attribute.modifiers
                            ],
                        }
                        for name, attribute in entity.attributes.items()
                    },
                    "metadata": entity.metadata,
                }
                for entity in world.registry.all()
            ],
            "relationships": [
                {
                    "source_id": relation.source_id,
                    "target_id": relation.target_id,
                    "relationship_type": relation.relationship_type,
                    "value": relation.value,
                    "metadata": relation.metadata,
                }
                for relation in world.relationships.values()
            ],
            "state": world.state,
            "pending_events": [
                {
                    "id": event.id,
                    "event_type": event.event_type,
                    "turn": event.turn,
                    "actors": event.actors,
                    "targets": event.targets,
                    "data": event.data,
                }
                for event in world.event_queue.get_pending()
            ],
        }

        if hasattr(file, "write"):
            file.write(json.dumps(payload, indent=2, default=str))
            return

        with open(file, "w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=2, default=str)

    @staticmethod
    def load(file: str | Any) -> World:
        if hasattr(file, "read"):
            payload = json.load(file)
        else:
            with open(file, "r", encoding="utf-8") as handle:
                payload = json.load(handle)

        world = World(turn=payload.get("turn", 1))
        for entity_data in payload.get("entities", []):
            from simulation_engine.attributes.attribute import Attribute
            from simulation_engine.attributes.modifier import Modifier
            from simulation_engine.core.entity import Entity

            entity = Entity(
                id=entity_data["id"],
                entity_type=entity_data["entity_type"],
                name=entity_data.get("name", ""),
                metadata=entity_data.get("metadata", {}),
            )
            for attr_name, attr_data in entity_data.get("attributes", {}).items():
                attribute = Attribute(
                    name=attr_name,
                    base_value=attr_data.get("base_value", 0),
                    min_value=attr_data.get("min_value"),
                    max_value=attr_data.get("max_value"),
                    modifiers=[
                        Modifier(
                            id=modifier_data["id"],
                            value=modifier_data.get("value", 0),
                            source=modifier_data.get("source", ""),
                            duration=modifier_data.get("duration", 1),
                        )
                        for modifier_data in attr_data.get("modifiers", [])
                    ],
                )
                entity.add_attribute(attribute)
            world.registry.add(entity)

        for relation_data in payload.get("relationships", []):
            from simulation_engine.relationships.relationship import Relationship

            world.add_relationship(
                Relationship(
                    source_id=relation_data["source_id"],
                    target_id=relation_data["target_id"],
                    relationship_type=relation_data["relationship_type"],
                    value=relation_data.get("value", 0),
                    metadata=relation_data.get("metadata", {}),
                )
            )

        world.state = payload.get("state", {})
        for event_data in payload.get("pending_events", []):
            from simulation_engine.events.event import Event

            world.event_queue.add(
                Event(
                    id=event_data["id"],
                    event_type=event_data["event_type"],
                    turn=event_data.get("turn", 1),
                    actors=event_data.get("actors", []),
                    targets=event_data.get("targets", []),
                    data=event_data.get("data", {}),
                )
            )

        return world
