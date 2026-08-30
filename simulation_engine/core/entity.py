from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from simulation_engine.attributes.attribute import Attribute


@dataclass
class Entity:
    id: str
    entity_type: str
    name: str = ""
    attributes: dict[str, Attribute] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)

    def add_attribute(self, attribute: Attribute) -> Attribute:
        self.attributes[attribute.name] = attribute
        return attribute

    def get_attribute(self, name: str) -> Attribute | None:
        return self.attributes.get(name)

    def set_attribute(self, name: str, value: float) -> Attribute:
        attr = self.attributes.get(name)
        if attr is None:
            attr = Attribute(name=name, base_value=value, min_value=None, max_value=None)
            self.attributes[name] = attr
        else:
            attr.set_value(value)
        return attr

    def remove_attribute(self, name: str) -> None:
        self.attributes.pop(name, None)

    def get_value(self, attribute_name: str) -> float | None:
        attr = self.attributes.get(attribute_name)
        return None if attr is None else attr.get_value()

    def __repr__(self) -> str:
        return f"Entity(id={self.id!r}, type={self.entity_type!r}, name={self.name!r})"
