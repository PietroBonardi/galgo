from typing import Any, List, Tuple

from genealgo.components.crossover.base import CrossOver


class SinglePointCrossOver(CrossOver):
    """Single-point crossover operation for sequence-based individuals."""

    def __init__(self, op_mod: str = "balance") -> None:
        """Initialize the single-point crossover operator.

        Args:
            op_mod (str): Mode for choosing the crossover point. Must be
                ``"balance"`` (half the shorter parent) or ``"min"`` (length of
                the shorter parent). Defaults to ``"balance"``.

        Raises:
            ValueError: If op_mod is not ``"min"`` or ``"balance"``.
        """
        if op_mod not in ("min", "balance"):
            raise ValueError(f"Invalid op_mod '{op_mod}'. Expected 'min' or 'balance'.")
        self._op_mod = op_mod

    def __call__(
        self, parent1: List[Any], parent2: List[Any]
    ) -> Tuple[List[Any], List[Any]]:
        """Perform a single-point crossover on two parents to produce two offspring.

        Args:
            parent1 (List[Any]): The first parent.
            parent2 (List[Any]): The second parent.

        Returns:
            Tuple[List[Any], List[Any]]: A tuple containing two offspring.
        """
        crossover_point = {
            "min": min(len(parent1), len(parent2)),
            "balance": min(len(parent1) // 2, len(parent2) // 2),
        }[self._op_mod]

        offspring1 = parent1[:crossover_point] + parent2[crossover_point:]
        offspring2 = parent2[:crossover_point] + parent1[crossover_point:]

        return offspring1, offspring2
