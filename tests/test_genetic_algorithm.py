import random
from typing import List

import pytest

import genealgo
from genealgo import (
    Fitness,
    GeneticAlgo,
    RandomResettingMutator,
    RouletteWheelSelector,
    SinglePointCrossOver,
)


class ExactMatchFitness(Fitness):
    def __init__(self, target: List[str]) -> None:
        self.target = target

    def evaluate(self, individual: List[str]) -> float:
        matches = sum(a == b for a, b in zip(self.target, individual))
        return matches / len(self.target)


def test_top_level_exports() -> None:
    expected = {
        "CrossOver",
        "Fitness",
        "GeneticAlgo",
        "Mutator",
        "ParentSelector",
        "Population",
        "RandomAdderMutator",
        "RandomResettingMutator",
        "RouletteWheelSelector",
        "SinglePointCrossOver",
        "SwapMutator",
    }
    assert expected.issubset(set(genealgo.__all__))


def test_genetic_algo_invalid_generations_raises() -> None:
    with pytest.raises(ValueError, match="generations must be at least 1"):
        GeneticAlgo(
            fitness=ExactMatchFitness(["a"]),
            parent_selector=RouletteWheelSelector(),
            crossover=SinglePointCrossOver(),
            mutator=RandomResettingMutator(0.1, ["a"]),
            generations=0,
        )


def test_genetic_algo_small_population_raises() -> None:
    ga = GeneticAlgo(
        fitness=ExactMatchFitness(["a", "b"]),
        parent_selector=RouletteWheelSelector(),
        crossover=SinglePointCrossOver(),
        mutator=RandomResettingMutator(0.1, ["a", "b"]),
        generations=5,
    )
    with pytest.raises(ValueError, match="at least two"):
        ga([["a", "b"]])
    with pytest.raises(ValueError, match="cannot be empty"):
        ga.best_gene([])


def test_genetic_algo_runs_and_early_stops() -> None:
    random.seed(0)
    target = ["a", "b", "c", "d"]
    ga = GeneticAlgo(
        fitness=ExactMatchFitness(target),
        parent_selector=RouletteWheelSelector(),
        crossover=SinglePointCrossOver(),
        mutator=RandomResettingMutator(0.0, ["a", "b", "c", "d"]),
        generations=20,
    )
    population = [
        ["a", "b", "x", "x"],
        ["x", "x", "c", "d"],
        ["a", "b", "c", "d"],
    ]
    history = ga(population)
    assert 1 <= len(history) <= 20
    assert history[-1] == target


def test_genetic_algo_completes_all_generations_when_unsolved() -> None:
    random.seed(0)
    ga = GeneticAlgo(
        fitness=ExactMatchFitness(["z", "z"]),
        parent_selector=RouletteWheelSelector(),
        crossover=SinglePointCrossOver(),
        mutator=RandomResettingMutator(0.0, ["a"]),
        generations=5,
    )
    history = ga([["a", "a"], ["a", "b"], ["b", "a"]])
    assert len(history) == 5
