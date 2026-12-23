import random
from typing import List

import pytest

from genealgo import (
    Population,
    RandomAdderMutator,
    RandomResettingMutator,
    RouletteWheelSelector,
    SinglePointCrossOver,
    SwapMutator,
)


class DummyPopulation(Population):
    def generate_individual(self) -> List[int]:
        return [1, 2, 3]


class TestPopulation:
    def test_generate_returns_expected_size(self) -> None:
        pop = DummyPopulation(pop_size=4).generate()
        assert len(pop) == 4
        assert all(ind == [1, 2, 3] for ind in pop)

    @pytest.mark.parametrize("size", [0, -1, -10])
    def test_invalid_pop_size_raises(self, size: int) -> None:
        with pytest.raises(ValueError, match="pop_size must be greater than 0"):
            DummyPopulation(pop_size=size)


class TestSinglePointCrossOver:
    def test_balance_mode(self) -> None:
        crossover = SinglePointCrossOver(op_mod="balance")
        c1, c2 = crossover([1, 2, 3, 4], [5, 6, 7, 8])
        assert c1 == [1, 2, 7, 8]
        assert c2 == [5, 6, 3, 4]

    def test_min_mode_different_lengths(self) -> None:
        crossover = SinglePointCrossOver(op_mod="min")
        c1, c2 = crossover([1, 2], [5, 6, 7, 8])
        assert c1 == [1, 2, 7, 8]
        assert c2 == [5, 6]

    def test_invalid_op_mod_raises(self) -> None:
        with pytest.raises(ValueError, match="Invalid op_mod"):
            SinglePointCrossOver(op_mod="invalid")


class TestRouletteWheelSelector:
    def test_prefers_distinct_parents(self) -> None:
        random.seed(42)
        selector = RouletteWheelSelector()
        population = [["a"], ["b"], ["c"]]
        fitnesses = [0.2, 0.5, 0.3]
        p1, p2 = selector.select(population, fitnesses)
        assert p1 != p2

    def test_zero_fitness_fallback(self) -> None:
        random.seed(42)
        selector = RouletteWheelSelector()
        population = [["a"], ["b"], ["c"]]
        p1, p2 = selector.select(population, [0.0, 0.0, 0.0])
        assert p1 != p2

    def test_converged_population_returns_two_individuals(self) -> None:
        random.seed(42)
        selector = RouletteWheelSelector()
        population = [["a"], ["a"], ["a"]]
        p1, p2 = selector.select(population, [1.0, 1.0, 1.0])
        assert p1 == ["a"] and p2 == ["a"]

    def test_validation_errors(self) -> None:
        selector = RouletteWheelSelector()
        with pytest.raises(ValueError, match="at least two"):
            selector.select([["a"]], [1.0])
        with pytest.raises(ValueError, match="same length"):
            selector.select([["a"], ["b"]], [1.0])
        with pytest.raises(ValueError, match="non-negative"):
            selector.select([["a"], ["b"]], [1.0, -0.1])


class TestMutators:
    def test_mutation_rate_property_and_validation(self) -> None:
        mutator = SwapMutator(mutation_rate=0.5)
        assert mutator.mutation_rate == 0.5
        assert mutator.get_mutation_rate() == 0.5

        mutator.set_mutation_rate(0.25)
        assert mutator.mutation_rate == 0.25

        with pytest.raises(ValueError, match="between 0.0 and 1.0"):
            SwapMutator(mutation_rate=1.5)
        with pytest.raises(ValueError, match="between 0.0 and 1.0"):
            mutator.mutation_rate = -0.1

    def test_swap_mutator_does_not_mutate_input(self) -> None:
        random.seed(1)
        mutator = SwapMutator(mutation_rate=1.0)
        original = [1, 2, 3, 4]
        mutated = mutator.mutate(original)
        assert original == [1, 2, 3, 4]
        assert sorted(mutated) == original
        assert mutated != original

    def test_swap_mutator_short_individual(self) -> None:
        mutator = SwapMutator(mutation_rate=1.0)
        assert mutator.mutate([1]) == [1]
        assert mutator.mutate([]) == []

    def test_random_resetting_mutator(self) -> None:
        random.seed(1)
        mutator = RandomResettingMutator(mutation_rate=1.0, characteristics="xy")
        original = ["a", "b", "c"]
        mutated = mutator.mutate(original)
        assert original == ["a", "b", "c"]
        assert len(mutated) == 3
        assert all(gene in ("x", "y") for gene in mutated)

    def test_random_resetting_empty_characteristics_raises(self) -> None:
        with pytest.raises(ValueError, match="cannot be empty"):
            RandomResettingMutator(mutation_rate=0.5, characteristics=[])

    def test_random_adder_mutator(self) -> None:
        random.seed(1)
        mutator = RandomAdderMutator(
            mutation_rate=1.0, characteristics=["z"], max_genes=3
        )
        original = ["a"]
        mutated = mutator.mutate(original)
        assert original == ["a"]
        assert 2 <= len(mutated) <= 4
        assert mutated[0] == "a"
        assert all(gene == "z" for gene in mutated[1:])

    def test_random_adder_validation(self) -> None:
        with pytest.raises(ValueError, match="cannot be empty"):
            RandomAdderMutator(mutation_rate=0.5, characteristics=[])
        with pytest.raises(ValueError, match="max_genes must be at least 1"):
            RandomAdderMutator(mutation_rate=0.5, characteristics=["a"], max_genes=0)
