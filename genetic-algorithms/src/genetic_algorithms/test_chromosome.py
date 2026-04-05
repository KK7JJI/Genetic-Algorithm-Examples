from typing import Tuple, Any, List
from .genetic_algorithm import GeneticAlgorithm
from .chromosome import Chromosome, T
from random import random
from copy import deepcopy


class TestChromosome(Chromosome):

    def __init__(self, lst: List[Any]) -> None:
        self.lst: List[Any] = lst

    def fitness(self) -> float:
        return random()

    @classmethod
    def random_instance(cls) -> "TestChromosome":
        lst: List[Any] = [x for x in range(0, 10)]
        return TestChromosome(lst)

    def crossover(self: T, other: T) -> Tuple[T, T]:
        return self, other

    def mutate(self) -> None:
        return
