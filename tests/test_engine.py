from simulation_engine.core.entity import Entity
from simulation_engine.core.registry import EntityRegistry
from simulation_engine.attributes.attribute import Attribute
from simulation_engine.actions.action import Action
from simulation_engine.actions.validator import ActionValidator
from simulation_engine.world.world import World
from simulation_engine.simulation.engine import SimulationEngine


def test_entity_and_registry_basic_behavior():
    registry = EntityRegistry()
    entity = Entity(id="e1", entity_type="general", name="Marcus")
    entity.add_attribute(Attribute(name="loyalty", base_value=70, min_value=0, max_value=100))

    registry.add(entity)

    assert registry.get("e1") is entity
    assert registry.exists("e1") is True
    assert registry.get_by_type("general") == [entity]
    assert entity.get_attribute("loyalty").get_value() == 70


def test_action_validator_rejects_missing_target_and_invalid_actor():
    world = World()
    actor = Entity(id="a1", entity_type="lord_commander", name="Arthur")
    target = Entity(id="t1", entity_type="general", name="Marcus")
    world.registry.add(actor)
    world.registry.add(target)

    valid_action = Action(id="action-1", actor_id="a1", action_type="dismiss", target_id="t1", parameters={"reason": "insubordination"})
    invalid_action = Action(id="action-2", actor_id="missing", action_type="dismiss", target_id="t1", parameters={})

    assert ActionValidator.validate(valid_action, world) is True
    assert ActionValidator.validate(invalid_action, world) is False


def test_simulation_engine_runs_a_turn_and_records_history():
    world = World()
    actor = Entity(id="a1", entity_type="lord_commander", name="Arthur")
    target = Entity(id="t1", entity_type="general", name="Marcus")
    actor.add_attribute(Attribute(name="authority", base_value=50, min_value=0, max_value=100))
    target.add_attribute(Attribute(name="loyalty", base_value=60, min_value=0, max_value=100))
    world.registry.add(actor)
    world.registry.add(target)

    engine = SimulationEngine(world=world)
    turn = engine.run_turn(
        player_actions=[
            Action(id="turn-1", actor_id="a1", action_type="dismiss", target_id="t1", parameters={"reason": "failure"})
        ]
    )

    assert turn.number == 1
    assert world.turn == 2
    assert engine.history.entries
    assert turn.player_actions[0].action_type == "dismiss"
