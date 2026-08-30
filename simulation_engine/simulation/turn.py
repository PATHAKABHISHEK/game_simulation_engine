from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from simulation_engine.actions.action import Action


@dataclass
class Turn:
    number: int
    player_actions: list[Action] = field(default_factory=list)
    npc_actions: list[Action] = field(default_factory=list)
    events: list[Any] = field(default_factory=list)
