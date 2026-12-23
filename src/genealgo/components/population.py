from abc import ABC, abstractmethod
from typing import Any, List


class Population(ABC):
    """Abstract base class representing a population of individuals.

    Attributes:
        _pop_size (int): The size of the population.
    """

    def __init__(self, pop_size: int) -> None:
        """Initialize a Population with the given size.

        Args:
            pop_size (int): The size of the population. Must be greater than 0.

        Raises:
            ValueError: If pop_size is not greater than 0.
        """
        if pop_size <= 0:
            raise ValueError("pop_size must be greater than 0.")
        self._pop_size = pop_size

    @abstractmethod
    def generate_individual(self) -> Any:
        """Generate a single individual.

        Returns:
            Any: A newly generated individual.

        Raises:
            NotImplementedError: This method should be overridden by subclasses.
        """
        raise NotImplementedError

    def generate(self) -> List[Any]:
        """Generate a population of individuals.

        Returns:
            List[Any]: A list of generated individuals.
        """
        return [self.generate_individual() for _ in range(self._pop_size)]
