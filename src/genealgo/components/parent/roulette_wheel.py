from genealgo.components.parent.base import ParentSelector
from typing import List, Tuple, Any
import random

class RouletteWheelSelector(ParentSelector):
    """
    Roulette Wheel Selector for genetic algorithms.

    This class implements a selection method based on roulette wheel selection,
    where individuals are selected proportionally to their fitness scores.
    """

    def select(self, population: List[Any], fitnesses: List[float]) -> Tuple[Any, Any]:
        """
        Selects two individuals from the population based on their fitness scores.

        This method uses the roulette wheel selection algorithm, where the probability of
        selecting an individual is proportional to its fitness score. It prefers selecting
        two distinct individuals when possible and falls back to two distinct indices if
        the population has converged.

        Args:
            population (List[Any]): A list of individuals in the population.
            fitnesses (List[float]): A list of non-negative fitness scores corresponding
                to the individuals in the population.

        Returns:
            Tuple[Any, Any]: A tuple containing two selected individuals from the
                population.
        """
        if len(population) < 2:
            raise ValueError("Population must contain at least two individuals.")
        if len(population) != len(fitnesses):
            raise ValueError("Population and fitnesses must have the same length.")
        if any(score < 0 for score in fitnesses):
            raise ValueError("Fitness scores must be non-negative.")

        tot_fitness = sum(fitnesses)
        if tot_fitness == 0:
            weights = [1.0] * len(population)
        else:
            weights = [score / tot_fitness for score in fitnesses]

        indices = list(range(len(population)))
        first_idx = random.choices(indices, weights=weights, k=1)[0]
        first = population[first_idx]

        # Prefer selecting a second parent with a distinct value and positive weight
        distinct_candidates = [
            i for i in indices if i != first_idx and population[i] != first and weights[i] > 0
        ]
        if distinct_candidates:
            candidate_weights = [weights[i] for i in distinct_candidates]
            second_idx = random.choices(distinct_candidates, weights=candidate_weights, k=1)[0]
        else:
            # Population has converged or only one individual has positive weight; pick another index
            remaining = [i for i in indices if i != first_idx]
            remaining_weights = [weights[i] for i in remaining]
            if sum(remaining_weights) > 0:
                second_idx = random.choices(remaining, weights=remaining_weights, k=1)[0]
            else:
                second_idx = random.choice(remaining)

        return first, population[second_idx]
