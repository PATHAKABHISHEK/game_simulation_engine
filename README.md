# Simulation Engine

A small, private simulation engine designed for building turn-based simulation logic used in game projects and experiments.

## Current version

Version `0.1.0` (see [pyproject.toml](pyproject.toml)).

## Features

- Simple turn-based engine with phase processing
- Action validation and event queuing
- Lightweight history tracking and entity registry

## Installation

Install from the local checkout for development:

```bash
python -m pip install -e .
```

Install directly from the repository (private):

```bash
python -m pip install "git+https://github.com/PATHAKABHISHEK/game_simulation_engine.git@0.1.0"
```

Requires Python 3.11 or newer (see [pyproject.toml](pyproject.toml)).

## Quickstart

Minimal example showing how to create a `World`, instantiate the `SimulationEngine`, and run a turn:

```python
from simulation_engine.simulation.engine import SimulationEngine
from simulation_engine.world.world import World

world = World()
engine = SimulationEngine(world)

# Run one turn (no actions)
turn = engine.run_turn()
print(f"Ran turn {turn.number}, world turn is now {world.turn}")
```

For more advanced usage, see the `simulation_engine` package modules:

- `simulation_engine.simulation` — engine, phases, turn management
- `simulation_engine.world` — `World`, event queue and registry
- `simulation_engine.actions` — `Action`, validation, and results

## Running tests

Run the test suite with `pytest` from the repository root:

```bash
python -m pip install -r requirements.txt  # optional if you maintain deps
python -m pytest -q
```

If you don't have `requirements.txt`, installing `pytest` in your environment is sufficient.

## Development

Recommended workflow:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .[dev]  # if you add dev extras
python -m pip install pytest
```

- Use `black`/`ruff` for formatting and linting if you adopt them.
- Keep the package version in sync with `pyproject.toml`.

## Contributing

Open an issue or submit a pull request. Follow branch/PR conventions used in your organization.

## License

This project is released under the MIT License. Add a `LICENSE` file at the repository root if you want the full text included.

## Maintainer / Contact

Maintained in the local workspace. For issues, open an issue in the repository or contact the project owner.
