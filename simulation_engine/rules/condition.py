from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Condition:
    subject: str
    attribute: str
    operator: str
    value: float | str | bool

    supported_operators = {"==", "!=", ">", "<", ">=", "<="}

    def evaluate(self, context: dict) -> bool:
        if self.operator not in self.supported_operators:
            raise ValueError(f"Unsupported operator: {self.operator}")

        subject_value = context.get(self.subject, {}).get(self.attribute)
        if subject_value is None:
            return False

        if self.operator == "==":
            return subject_value == self.value
        if self.operator == "!=":
            return subject_value != self.value
        if self.operator == ">":
            return subject_value > self.value
        if self.operator == "<":
            return subject_value < self.value
        if self.operator == ">=":
            return subject_value >= self.value
        if self.operator == "<=":
            return subject_value <= self.value
        raise ValueError(f"Unhandled operator: {self.operator}")
