from __future__ import annotations

from typing import TYPE_CHECKING

from simulation_engine.actions.action import Action

if TYPE_CHECKING:
    from simulation_engine.world.world import World


class ActionValidator:
    @staticmethod
    def validate(action: Action, world: "World") -> bool:
        if not action.actor_id:
            return False
        if not world.registry.exists(action.actor_id):
            return False
        if action.target_id is not None and not world.registry.exists(action.target_id):
            return False
        if not action.action_type:
            return False
        if not isinstance(action.parameters, dict):
            return False
        return True
