from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class ActionResult:
    success: bool = False
    changes: dict[str, Any] = field(default_factory=dict)
    events: list[str] = field(default_factory=list)
    message: str = ""

    def __bool__(self) -> bool:
        return self.success
