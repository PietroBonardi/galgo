"""Standalone script that runs galgo on a target word and renders a video."""

import argparse
import random
import string
from pathlib import Path
from typing import List, Sequence, Tuple

from galgo import (
    Fitness,
    GeneticAlgo,
    Population,
    RandomResettingMutator,
    RouletteWheelSelector,
    SinglePointCrossOver,
)
from galgo.visualization import render_word_evolution_video


def levenshtein_distance(a: Sequence[str], b: Sequence[str]) -> int:
    """Compute Levenshtein edit distance between two character sequences."""
    if len(a) < len(b):
        return levenshtein_distance(b, a)
    if not b:
        return len(a)

    previous = list(range(len(b) + 1))
    for i, ch_a in enumerate(a, start=1):
        current = [i]
        for j, ch_b in enumerate(b, start=1):
            insert_cost = current[j - 1] + 1
            delete_cost = previous[j] + 1
            replace_cost = previous[j - 1] + (ch_a != ch_b)
            current.append(min(insert_cost, delete_cost, replace_cost))
        previous = current
    return previous[-1]


class StringPopulation(Population):
    """Generates random character-list individuals within a length range."""

    def __init__(
        self,
        pop_size: int,
        alphabet: str,
        individual_size: Tuple[int, int],
    ) -> None:
        super().__init__(pop_size)
        lb, ub = individual_size
        if lb < 1 or ub < lb:
            raise ValueError(f"Invalid individual_size range: ({lb}, {ub})")
        self._alphabet = alphabet
        self._lb = lb
        self._ub = ub

    def generate_individual(self) -> List[str]:
        length = random.randint(self._lb, self._ub)
        return [random.choice(self._alphabet) for _ in range(length)]


class LevenshteinFitness(Fitness):
    """Inverse Levenshtein distance fitness (1.0 on exact match)."""

    def __init__(self, target: str) -> None:
        self.target = list(target)

    def evaluate(self, individual: List[str]) -> float:
        distance = levenshtein_distance(self.target, individual)
        return 1.0 / (distance + 1)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Evolve a target word with galgo and render a video of the best word per generation."
    )
    parser.add_argument(
        "--target",
        default="ciao",
        help="Target word to evolve toward (default: 'ciao').",
    )
    parser.add_argument(
        "--output",
        default="evolution.mp4",
        help="Output video path, .mp4 or .gif (default: 'evolution.mp4').",
    )
    parser.add_argument(
        "--pop-size",
        type=int,
        default=300,
        help="Population size (default: 300).",
    )
    parser.add_argument(
        "--generations",
        type=int,
        default=150,
        help="Maximum number of generations (default: 150).",
    )
    parser.add_argument(
        "--mutation-rate",
        type=float,
        default=0.15,
        help="Per-gene mutation probability (default: 0.15).",
    )
    parser.add_argument(
        "--fps",
        type=int,
        default=12,
        help="Video frames per second (default: 12).",
    )
    parser.add_argument(
        "--hold-seconds",
        type=float,
        default=2.0,
        help="Seconds to pause on the final word (default: 2.0).",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Optional random seed for reproducibility.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.seed is not None:
        random.seed(args.seed)

    target = args.target
    alphabet = "".join(sorted(set(string.ascii_lowercase + target)))
    min_len = max(1, len(target) // 2)
    max_len = max(len(target) * 2, len(target) + 4)

    population = StringPopulation(
        pop_size=args.pop_size,
        alphabet=alphabet,
        individual_size=(min_len, max_len),
    ).generate()

    ga = GeneticAlgo(
        fitness=LevenshteinFitness(target),
        parent_selector=RouletteWheelSelector(),
        crossover=SinglePointCrossOver(op_mod="balance"),
        mutator=RandomResettingMutator(
            mutation_rate=args.mutation_rate,
            characteristics=alphabet,
        ),
        generations=args.generations,
    )

    best_genes = ga(population)
    words = ["".join(gene) for gene in best_genes]
    output_path = render_word_evolution_video(
        words,
        Path(args.output),
        target=target,
        fps=args.fps,
        hold_seconds=args.hold_seconds,
    )

    reached = words[-1] == target
    status = "reached target" if reached else "stopped at closest match"
    print(
        f"Generations: {len(words)} | Final word: '{words[-1]}' ({status}) | Saved: {output_path}"
    )


if __name__ == "__main__":
    main()
