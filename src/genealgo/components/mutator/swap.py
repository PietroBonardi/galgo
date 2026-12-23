import random
from typing import Any, List

from genealgo.components.mutator.base import Mutator


class SwapMutator(Mutator):
    """A mutator that swaps the positions of two randomly selected genes."""

    def mutate(self, individual: List[Any]) -> List[Any]:
        """Mutate the individual by swapping two randomly selected genes.

        Args:
            individual (List[Any]): The individual to be mutated.

        Returns:
            List[Any]: The mutated individual.
        """
        mutated = individual.copy()
        if random.random() < self.mutation_rate:
            if len(mutated) < 2:
                return mutated
            idx1, idx2 = random.sample(range(len(mutated)), 2)
            mutated[idx1], mutated[idx2] = mutated[idx2], mutated[idx1]

        return mutated
