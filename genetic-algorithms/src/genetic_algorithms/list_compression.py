from __future__ import annotations
from typing import Tuple, List, Any, cast
from .chromosome import Chromosome, T
from .genetic_algorithm import GeneticAlgorithm
from random import sample, shuffle
from copy import deepcopy
from zlib import compress
from sys import getsizeof
from pickle import dumps

PEOPLE: List[str] = ["Micheal", "Sarah", "Joshua", "Narine", "David",
                     "Sajid", "Melanie", "Daniel", "Wei", "Dean", "Brian",
                     "Murat", "Lisa"]


class ListCompression(Chromosome):

    def __init__(self, lst: List[Any]) -> None:
        self.lst: List[Any] = lst

    @property
    def bytes_compressed(self) -> int:
        return getsizeof(compress(dumps(self.lst)))

    def fitness(self) -> float:
        return 1.0/float(self.bytes_compressed)

    @classmethod
    def random_instance(cls) -> ListCompression:
        mylst: List[str] = deepcopy(PEOPLE)
        shuffle(mylst)
        return ListCompression(mylst)

    def crossover(self: T, other: T) -> Tuple[T, T]:
        self_s = cast("ListCompression", self)
        other_s = cast("ListCompression", other)
        child1: "ListCompression" = deepcopy(self_s)
        child2: "ListCompression" = deepcopy(other_s)
        idx1, idx2 = sample(range(len(self_s.lst)), k=2)
        l1, l2 = child1.lst[idx1], child2.lst[idx2]
        child1.lst[child1.lst.index(l2)], \
            child1.lst[idx2] = child2.lst[idx1], l2
        child2.lst[child2.lst.index(l1)], \
            child2.lst[idx1] = child1.lst[idx2], l1

        return cast("T", self_s), cast("T", other_s)

    def mutate(self) -> None:
        idx1, idx2 = sample(range(len(self.lst)), k=2)
        self.lst[idx1], self.lst[idx2] = self.lst[idx2], self.lst[idx1]

    def __str__(self) -> str:
        return f"Order: {self.lst} Bytes: {self.bytes_compressed}"


if __name__ == "__main__":
    initial_population: List[ListCompression] = \
        [ListCompression.random_instance() for _ in range(1000)]
    ga: GeneticAlgorithm[ListCompression] = GeneticAlgorithm(
        initial_population=initial_population,
        threshold=1.0,
        max_generations=10,
        mutation_chance=0.2,
        crossover_chance=0.7,
        selection_type=GeneticAlgorithm.SelectionType.ADV_TOURNAMENT)
    result: ListCompression = ga.run()
    print(result)
