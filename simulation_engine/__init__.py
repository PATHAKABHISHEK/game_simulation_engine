"""Minimal generic simulation engine."""

from .core.entity import Entity
from .core.registry import EntityRegistry
from .core.context import SimulationContext
from .world.world import World
from .simulation.engine import SimulationEngine

__version__ = "0.1.0"

__all__ = [
    "Entity",
    "EntityRegistry",
    "SimulationContext",
    "World",
    "SimulationEngine",
    "__version__",
]
