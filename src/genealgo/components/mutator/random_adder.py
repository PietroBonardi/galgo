import random
from typing import Any, List, Sequence

from genealgo.components.mutator.base import Mutator


class RandomAdderMutator(Mutator):
    """A mutator that appends random genes from a configured pool."""

    def __init__(
        self,
        mutation_rate: float,
        characteristics: Sequence[Any],
        max_genes: int = 5,
    ) -> None:
        """Initialize the RandomAdderMutator.

        Args:
            mutation_rate (float): The probability of adding each candidate gene.
            characteristics (Sequence[Any]): The pool of values for added genes.
            max_genes (int): Maximum number of candidate genes to add. Must be >= 1.

        Raises:
            ValueError: If characteristics is empty or max_genes is less than 1.
        """
        super().__init__(mutation_rate)
        if not characteristics:
            raise ValueError("characteristics cannot be empty.")
        if max_genes < 1:
            raise ValueError("max_genes must be at least 1.")
        self.max_genes = max_genes
        self.characteristics = characteristics

    def mutate(self, individual: List[Any]) -> List[Any]:
        """Mutate the individual by appending random genes from the configured pool.

        Args:
            individual (List[Any]): The individual to be mutated.

        Returns:
            List[Any]: The mutated individual.
        """
        mutated = individual.copy()
        genes_to_add = random.randint(1, self.max_genes)

        for _ in range(genes_to_add):
            if random.random() < self.mutation_rate:
                mutated.append(random.choice(self.characteristics))

        return mutated
