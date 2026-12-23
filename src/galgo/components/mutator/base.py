from abc import ABC, abstractmethod
from typing import Any


class Mutator(ABC):
    """Abstract base class responsible for applying mutations to individuals.

    Attributes:
        mutation_rate (float): The probability at which mutations occur (0.0 to 1.0).
    """

    def __init__(self, mutation_rate: float) -> None:
        """Initialize a Mutator with the given mutation rate.

        Args:
            mutation_rate (float): The probability at which mutations occur.
                Must be between 0.0 and 1.0 inclusive.

        Raises:
            ValueError: If mutation_rate is outside [0.0, 1.0].
        """
        self.mutation_rate = mutation_rate

    @property
    def mutation_rate(self) -> float:
        """Get the current mutation rate."""
        return self._mutation_rate

    @mutation_rate.setter
    def mutation_rate(self, value: float) -> None:
        """Set the mutation rate, validating that it lies in [0.0, 1.0]."""
        if not 0.0 <= value <= 1.0:
            raise ValueError("mutation_rate must be between 0.0 and 1.0.")
        self._mutation_rate = value

    def set_mutation_rate(self, value: float) -> None:
        """Set the mutation rate.

        Args:
            value (float): The new mutation rate.
        """
        self.mutation_rate = value

    def get_mutation_rate(self) -> float:
        """Get the current mutation rate.

        Returns:
            float: The current mutation rate.
        """
        return self.mutation_rate

    @abstractmethod
    def mutate(self, individual: Any) -> Any:
        """Apply a mutation to the given individual.

        Args:
            individual (Any): The individual to be mutated.

        Returns:
            Any: The mutated individual.

        Raises:
            NotImplementedError: This method should be overridden by subclasses.
        """
        raise NotImplementedError
