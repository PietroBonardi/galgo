from typing import Any, List
import random
from genealgo.components.mutator.base import Mutator

class SwapMutator(Mutator):
    """
    A mutator that swaps the positions of two randomly selected genes in the offspring.
    """

    def mutate(self, offspring: List[Any]) -> List[Any]:
        """
        Mutate the offspring by swapping the positions of two randomly selected genes.

        Args:
            offspring (List[Any]): The offspring to be mutated.

        Returns:
            List[Any]: The mutated offspring.
        """
        mutated = offspring.copy()
        if random.random() < self.get_mutation_rate():
            # Ensure there are at least two genes to swap
            if len(mutated) < 2:
                return mutated
            # swap the genes
            idx1, idx2 = random.sample(range(len(mutated)), 2)
            mutated[idx1], mutated[idx2] = mutated[idx2], mutated[idx1]

        return mutated
