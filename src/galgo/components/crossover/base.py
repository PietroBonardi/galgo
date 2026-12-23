from abc import ABC, abstractmethod
from typing import Any, Tuple


class CrossOver(ABC):
    """Abstract base class for crossover operations in genetic algorithms."""

    @abstractmethod
    def __call__(self, parent1: Any, parent2: Any) -> Tuple[Any, Any]:
        """Perform a crossover operation on two parents to produce two offspring.

        Args:
            parent1 (Any): The first parent.
            parent2 (Any): The second parent.

        Returns:
            Tuple[Any, Any]: A tuple containing two offspring.
        """
        raise NotImplementedError("Subclasses should implement this method.")
