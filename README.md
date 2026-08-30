# Simulation Engine

Private local package for a generic simulation engine.

## Version

The package version is explicitly set to `0.1.0` in both the project metadata and the Python package.

## Install from GitHub

Install directly from the package repository:

```bash
python -m pip install "git+https://github.com/PATHAKABHISHEK/game_simulation_engine.git@0.1.0"
```

If you want to work on the code in the local checkout instead, use:

```bash
python -m pip install -e .
```

This keeps the package private and versioned while referencing the GitHub source that you specified.

## Import

```python
import simulation_engine
from simulation_engine import SimulationEngine, World, Entity

print(simulation_engine.__version__)
```

## License

This project is released under the MIT license.
