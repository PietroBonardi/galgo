from abc import ABC, abstractmethod
from typing import Any


class Fitness(ABC):
    """Abstract base class for fitness evaluation."""

    @abstractmethod
    def evaluate(self, individual: Any) -> float:
        """Evaluate the fitness of an individual.

        Args:
            individual (Any): The individual to evaluate.

        Returns:
            float: The fitness value of the individual.
        """
        raise NotImplementedError
