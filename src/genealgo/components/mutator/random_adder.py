from typing import Any, List
import random
from genealgo.components.mutator.base import Mutator


class RandomAdderMutator(Mutator):
    """
    A mutator that add random genes within a specified range.
    """

    def __init__(
        self, mutation_rate: float, characteristic: List[Any], max_genes: int = 5
    ):
        """
        Initialize the RandomAdderMutator with a mutation rate, value pool, and max genes to add.

        Args:
            mutation_rate (float): The probability of adding each candidate gene.
            characteristic (List[Any]): The pool of values for added genes.
            max_genes (int): Maximum number of candidate genes to add. Must be >= 1.
        """
        super().__init__(mutation_rate)
        if max_genes < 1:
            raise ValueError("max_genes must be at least 1.")
        self.max_genes = max_genes
        self.characteristic = characteristic

    def mutate(self, offspring: List[Any]) -> List[Any]:
        """
        Mutate the offspring by appending random genes from the configured pool.

        Args:
            offspring (List[Any]): The offspring to be mutated.

        Returns:
            List[Any]: The mutated offspring.
        """
        mutated = offspring.copy()
        genes_to_add = random.randint(1, self.max_genes)

        for _ in range(genes_to_add):
            if random.random() < self.get_mutation_rate():
                mutated.append(random.choice(self.characteristic))

        return mutated
