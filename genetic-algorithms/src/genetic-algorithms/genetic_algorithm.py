from __future__ import annotations
from typing import TypeVar, Generic, List, Tuple, Callable
from enum import Enum
from random import choices, random, sample
from heapq import nlargest
from statistics import mean
from chromosome import Chromosome

C = TypeVar("C", bound=Chromosome)


class GeneticAlgorithm(Generic[C]):
    class SelectionType(Enum):
        ROULETTE = 1
        TOURNAMENT = 2
        ADV_TOURNAMENT = 3

    def __init__(
        self,
        initial_population: List[C],
        threshold: float,
        selection_type: SelectionType = SelectionType.TOURNAMENT,
        max_generations: int = 100,
        mutation_chance: float = 0.01,
        crossover_chance: float = 0.7,
    ) -> None:
        self._population: List[C] = initial_population
        self._threshold: float = threshold
        self._max_generations: int = max_generations
        self._mutation_chance: float = mutation_chance
        self._crossover_chance: float = crossover_chance
        self._selection_type: GeneticAlgorithm.SelectionType = selection_type
        self._fitness_key: Callable[..., float] = type(
            self._population[0]).fitness

    def _pick_roulette(self, wheel: List[float]) -> Tuple[C, C]:
        a, b = tuple(choices(self._population, weights=wheel, k=2))
        return a, b

    def _pick_tournament(self, num_participants: int) -> Tuple[C, C]:
        participants: List[C] = choices(self._population, k=num_participants)
        a, b = tuple(nlargest(2, participants, key=self._fitness_key))
        return a, b

    def _pick_tournament_adv(self, num_participants: int) -> Tuple[C, C]:
        participants: List[C] = choices(self._population, k=num_participants)
        participants.sort(key=self._fitness_key)
        a, b = self._select(participants: List[C]) -> Tuple[C, C]
        return a, b

    def _select(self, population: List[C]) -> Tuple[C, C]:
        a = self._pick_one(population)
        population.remove(a)
        b = self._pick_one(population)
        return a, b

    def _pick_one(self, population: List[C]):
            return choices(population,
                           weights=self._weights(len(population)))[0]

    def _weights(self, n: int) -> List[float]:
        weights: List[float] = [1/x**2 for x in range(len(self._population))]
        norm_factor: float = 1.0/sum(weights)
        weights = [norm_factor*x for x in weights]

        return weights

    def _reproduce_and_replace(self) -> None:
        new_population: List[C] = []
        while len(new_population) < len(self._population):
            match self._selection_type:
                case GeneticAlgorithm.SelectionType.ROULETTE:
                    parents: Tuple[C, C] = self._pick_roulette(
                        [x.fitness() for x in self._population]
                    )
                case GeneticAlgorithm.SelectionType.TOURNAMENT:
                    parents = self._pick_tournament(len(self._population) // 2)
                case GeneticAlgorithm.SelectionType.ADV_TOURNAMENT:
                    parents = self._pick_tournament_adv(len(self._population) // 2)

            if random() < self._crossover_chance:
                new_population.extend(parents[0].crossover(parents[1]))
            else:
                new_population.extend(parents)

        if len(new_population) > len(self._population):
            new_population.pop()

        self._population = new_population

    def _mutate(self) -> None:
        for individual in self._population:
            if random() < self._mutation_chance:
                individual.mutate()

    def run(self) -> C:
        best: C = max(self._population, key=self._fitness_key)
        for generation in range(self._max_generations):
            if best.fitness() >= self._threshold:
                return best
            print(
                f"Generation {generation} Best {best.fitness()} Avg "
                + f"{mean(map(self._fitness_key, self._population))}"
            )
            self._reproduce_and_replace()
            self._mutate()
            highest: C = max(self._population, key=self._fitness_key)
            if highest.fitness() > best.fitness():
                best = highest

        return best
