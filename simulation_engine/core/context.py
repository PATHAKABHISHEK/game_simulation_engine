from __future__ import annotations

from dataclasses import dataclass, field
import random as _random
from typing import Any

from simulation_engine.world.world import World


@dataclass
class SimulationContext:
    world: World
    turn: int | None = None
    random: Any = field(default_factory=_random.Random)

    def __post_init__(self) -> None:
        if self.turn is None:
            self.turn = self.world.turn
