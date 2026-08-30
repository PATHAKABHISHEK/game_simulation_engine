from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from simulation_engine.actions.action import Action
from simulation_engine.actions.validator import ActionValidator
from simulation_engine.events.event import Event
from simulation_engine.history.history import History
from simulation_engine.simulation.phase import DEFAULT_PHASES, Phase
from simulation_engine.simulation.turn import Turn
from simulation_engine.world.world import World


@dataclass
class SimulationEngine:
    world: World
    phases: list[Phase] = field(default_factory=lambda: DEFAULT_PHASES.copy())
    history: History = field(default_factory=History)

    def run_turn(self, player_actions: list[Action] | None = None, npc_actions: list[Action] | None = None) -> Turn:
        turn = Turn(number=self.world.turn)
        if player_actions is not None:
            turn.player_actions = list(player_actions)
        if npc_actions is not None:
            turn.npc_actions = list(npc_actions)

        for phase in sorted(self.phases, key=lambda p: p.execution_order):
            if phase.name == "Player Actions":
                for action in turn.player_actions:
                    if ActionValidator.validate(action, self.world):
                        message = f"{action.actor_id} performed {action.action_type}"
                        turn.events.append(Event(
                            id=f"event-{self.world.turn}-{len(turn.events) + 1}",
                            event_type=action.action_type,
                            turn=self.world.turn,
                            actors=[action.actor_id],
                            targets=[action.target_id] if action.target_id else [],
                            data={"action": action, "message": message},
                        ))
                        self.history.add(
                            turn=self.world.turn,
                            event=action.action_type,
                            description=message,
                            entities_involved=[action.actor_id, action.target_id] if action.target_id else [action.actor_id],
                        )
            elif phase.name == "Events":
                for event in turn.events:
                    self.world.event_queue.add(event)

        self.world.turn += 1
        return turn
