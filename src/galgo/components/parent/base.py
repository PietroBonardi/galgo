from abc import ABC, abstractmethod
from typing import Any, List, Tuple


class ParentSelector(ABC):
    """Abstract base class for parent selection strategies."""

    @abstractmethod
    def select(self, population: List[Any], fitnesses: List[float]) -> Tuple[Any, Any]:
        """Select two parents from the population based on fitness scores.

        Args:
            population (List[Any]): List of individuals in the population.
            fitnesses (List[float]): List of fitness scores corresponding to
                the individuals.

        Returns:
            Tuple[Any, Any]: Two selected parents.
        """
        raise NotImplementedError
