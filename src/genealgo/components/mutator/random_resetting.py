import random
from typing import Any, List, Sequence

from genealgo.components.mutator.base import Mutator


class RandomResettingMutator(Mutator):
    """A mutator that resets genes to random values from a configured pool."""

    def __init__(self, mutation_rate: float, characteristics: Sequence[Any]) -> None:
        """Initialize the RandomResettingMutator.

        Args:
            mutation_rate (float): The probability of mutation for each gene.
            characteristics (Sequence[Any]): The pool of values for resetting genes.

        Raises:
            ValueError: If characteristics is empty.
        """
        super().__init__(mutation_rate)
        if not characteristics:
            raise ValueError("characteristics cannot be empty.")
        self.characteristics = characteristics

    def mutate(self, individual: List[Any]) -> List[Any]:
        """Mutate the individual by resetting genes to random values from the pool.

        Args:
            individual (List[Any]): The individual to be mutated.

        Returns:
            List[Any]: The mutated individual.
        """
        mutated = individual.copy()
        for i in range(len(mutated)):
            if random.random() < self.mutation_rate:
                mutated[i] = random.choice(self.characteristics)

        return mutated
