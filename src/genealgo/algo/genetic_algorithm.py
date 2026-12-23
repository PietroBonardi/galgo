from typing import Any, List, Optional, Tuple

from genealgo.components.crossover.base import CrossOver
from genealgo.components.fitness import Fitness
from genealgo.components.mutator.base import Mutator
from genealgo.components.parent.base import ParentSelector


class GeneticAlgo:
    """A class to represent a genetic algorithm.

    Attributes:
        fitness (Fitness): The fitness evaluation component.
        parent_selector (ParentSelector): The parent selection component.
        mutator (Mutator): The mutation component.
        crossover (CrossOver): The crossover component.
        generations (int): The number of generations to run the algorithm.
    """

    def __init__(
        self,
        fitness: Fitness,
        parent_selector: ParentSelector,
        mutator: Mutator,
        crossover: CrossOver,
        generations: int = 10,
    ) -> None:
        """Initialize the GeneticAlgo class with the specified components.

        Args:
            fitness (Fitness): The fitness evaluation component.
            parent_selector (ParentSelector): The parent selection component.
            mutator (Mutator): The mutation component.
            crossover (CrossOver): The crossover component.
            generations (int): The number of generations to run the algorithm.
                Must be at least 1. Defaults to 10.

        Raises:
            ValueError: If generations is less than 1.
        """
        if generations < 1:
            raise ValueError("generations must be at least 1.")
        self.fitness = fitness
        self.parent_selector = parent_selector
        self.crossover = crossover
        self.mutator = mutator
        self.generations = generations

    def compute_fitness(self, population: List[Any]) -> List[float]:
        """Compute the fitness of each individual in the population.

        Args:
            population (List[Any]): The population of individuals.

        Returns:
            List[float]: A list of fitness values corresponding to the individuals.
        """
        return [self.fitness.evaluate(individual) for individual in population]

    def select_parents(
        self, population: List[Any], fitnesses: List[float]
    ) -> Tuple[Any, Any]:
        """Select two parents from the population based on their fitnesses.

        Args:
            population (List[Any]): The population of individuals.
            fitnesses (List[float]): The fitness values of the individuals.

        Returns:
            Tuple[Any, Any]: A tuple containing two selected parents.
        """
        return self.parent_selector.select(population=population, fitnesses=fitnesses)

    def best_gene(
        self, population: List[Any], fitnesses: Optional[List[float]] = None
    ) -> Tuple[Any, float]:
        """Find the best individual in the population based on fitness.

        Args:
            population (List[Any]): The population of individuals.
            fitnesses (Optional[List[float]]): Optional precomputed fitness values.

        Returns:
            Tuple[Any, float]: A tuple containing the best individual and its fitness.

        Raises:
            ValueError: If population is empty.
        """
        if not population:
            raise ValueError("Population cannot be empty.")
        scores = (
            fitnesses if fitnesses is not None else self.compute_fitness(population)
        )
        return max(zip(population, scores), key=lambda x: x[1])

    def __call__(self, population: List[Any]) -> List[Any]:
        """Run the genetic algorithm for the specified number of generations.

        Args:
            population (List[Any]): The initial population of individuals.

        Returns:
            List[Any]: A list of the best individuals from each generation.

        Raises:
            ValueError: If population has fewer than two individuals.
        """
        if len(population) < 2:
            raise ValueError("Population must contain at least two individuals.")

        best_genes = []
        pop_size = len(population)

        for _ in range(self.generations):
            fitnesses = self.compute_fitness(population)
            new_pop = []
            for _ in range((pop_size + 1) // 2):
                parent1, parent2 = self.select_parents(population, fitnesses)
                offspring1, offspring2 = self.crossover(parent1, parent2)
                offspring1 = self.mutator.mutate(offspring1)
                offspring2 = self.mutator.mutate(offspring2)
                new_pop.extend([offspring1, offspring2])

            population = new_pop[:pop_size]
            best_genes.append(self.best_gene(population))

            # Early stop condition
            if best_genes[-1][1] == 1:
                return [ind for ind, _ in best_genes]

        return [ind for ind, _ in best_genes]
