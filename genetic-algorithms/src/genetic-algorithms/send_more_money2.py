from typing import Tuple, List, Type
from chromosome import Chromosome, T
from genetic_algorithm import GeneticAlgorithm
from random import shuffle, sample
from copy import deepcopy

class SendMorMoney2(Chromosome):
    def __init__(self, letters: List[str]) -> None:
        ...

    def fitness(self) -> float:
        ...

    @classmethod
    def random_instance(cls: type[T]) -> T:
        ...

    def crossover(self, other: T) -> Tuple[T, T]:
        ...

    def mutate(self) -> None:
        ...

    def __str__(self) -> str:
        ...

if __name__ == "__main__":
    ...