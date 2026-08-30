from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Phase:
    name: str
    execution_order: int
    metadata: dict[str, object] = field(default_factory=dict)


DEFAULT_PHASES = [
    Phase(name="NPC Decisions", execution_order=1),
    Phase(name="Player Actions", execution_order=2),
    Phase(name="Action Resolution", execution_order=3),
    Phase(name="Rules / World Updates", execution_order=4),
    Phase(name="Events", execution_order=5),
    Phase(name="History", execution_order=6),
]
