from typing import Tuple, cast, List
from .genetic_algorithm import GeneticAlgorithm
from .chromosome import Chromosome, T
from random import randrange, random
from copy import deepcopy


class SimpleEquation(Chromosome):
    def __init__(self, x: int, y: int) -> None:
        self.x: int = x
        self.y: int = y

    def fitness(self) -> float:
        return 6 * self.x - self.x * self.x + 4 * self.y - self.y * self.y

    @classmethod
    def random_instance(cls) -> "SimpleEquation":
        return SimpleEquation(randrange(100), randrange(100))

    def crossover(self: T, other: T) -> Tuple[T, T]:
        self_s = cast("SimpleEquation", self)
        other_s = cast("SimpleEquation", other)
        child1: "SimpleEquation" = deepcopy(self_s)
        child2: "SimpleEquation" = deepcopy(other_s)
        child1.y = other_s.y
        child2.y = self_s.y
        return cast("T", child1), cast("T", child2)

    def mutate(self) -> None:
        if random() > 0.5:
            if random() > 0.5:
                self.x += 1
            else:
                self.x -= 1
        else:
            if random() > 0.5:
                self.y += 1
            else:
                self.y -= 1

    def __str__(self) -> str:
        return f"X: {self.x} Y:{self.y} Fitness: {self.fitness()}"


if __name__ == "__main__":
    initial_population: List["SimpleEquation"] = [
        SimpleEquation.random_instance() for _ in range(20)
    ]

    ga: GeneticAlgorithm["SimpleEquation"] = GeneticAlgorithm(
        initial_population=initial_population,
        threshold=13.0,
        max_generations=100,
        mutation_chance=0.1,
        crossover_chance=0.7,
    )

    result: SimpleEquation = ga.run()
    print(result)
