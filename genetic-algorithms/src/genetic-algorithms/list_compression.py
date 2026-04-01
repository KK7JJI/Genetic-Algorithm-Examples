from __future__ import annotations
from typing import Tuple, List, Any
from chromosome import Chromosome, T
from genetic_algorithm import GeneticAlgorithm
from random import shuffle, sample
from copy import deepcopy
from zlib import compress
from sys import getsizeof
from pickle import dumps

class ListCompression(Chromosome):

    def __init__(self, lst: List[Any]) -> None:
        ...

    @property
    def bytes_compressed(self) -> int:
        ...

    def fitness(self) -> float:
        ...

    @classmethod
    def random_instance(cls) -> ListCompression:
        ...

    def crossoover(self, other: T) -> Tuple(T, T):
        ...

    def mutate(self) -> None:
        ...

    def __str__(self) -> str:
        ...

if __name__ == "__main__":
    initial_population: List[ListCompression] = [ListCompression.random_instance() for _ in range(1000)]
    ga: GeneticAlgorithm[ListCompression] = GeneticAlgorithm(
        initial_population=initial_population,
        threshold=1.0,
        max_generations=1000,
        mutation_chance=0.2,
        crossover_chance=0.7,
        selection_type=GeneticAlgorithm.SelectionType.TOURNAMENT)
    result: ListCompression = ga.run()
    print(result)