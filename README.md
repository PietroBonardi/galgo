# GALGO

[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue)

### Overview

![Logo](./media/galgo-logo.png)

GALGO (`genealgo`) is a modular Python implementation of the genetic algorithm, designed for flexibility and ease of use.

### Installation

Install the package locally in editable mode:

```bash
pip install -e .
```

To install optional dependencies for running examples or development:

```bash
pip install -e ".[examples]"
pip install -e ".[dev]"
```

### Examples

To demonstrate the functionality of GALGO, an `examples/` folder is included with [string_vanilla.ipynb](examples/string_vanilla.ipynb). This notebook walks through evolving random strings toward a target string, showing how to subclass `Population` and `Fitness` and wire up `GeneticAlgo`.

### Key Components

To use the genetic algorithm, extend these abstract base classes (available directly from `genealgo`):

- **Population (`genealgo.Population`)**: Manages individual generation for the initial population.
- **Fitness (`genealgo.Fitness`)**: Evaluates the fitness score of an individual.

Built-in operators included:

- **Parent Selection**: `RouletteWheelSelector`
- **Crossover**: `SinglePointCrossOver`
- **Mutators**: `SwapMutator`, `RandomResettingMutator`, `RandomAdderMutator`

### WIP

- Upgrade early stopping
- Enhance offspring evolution
- Add visualization tool

### Project Structure

```text
.
├── examples/
│   └── string_vanilla.ipynb
├── media/
│   └── galgo-logo.png
├── src/
│   └── genealgo/
│       ├── algo/
│       │   └── genetic_algorithm.py
│       └── components/
│           ├── crossover/
│           │   ├── base.py
│           │   └── single_point.py
│           ├── mutator/
│           │   ├── base.py
│           │   ├── random_adder.py
│           │   ├── random_resetting.py
│           │   └── swap.py
│           ├── parent/
│           │   ├── base.py
│           │   └── roulette_wheel.py
│           ├── fitness.py
│           └── population.py
├── tests/
│   ├── test_components.py
│   └── test_genetic_algorithm.py
├── Makefile
├── pyproject.toml
└── README.md
```
