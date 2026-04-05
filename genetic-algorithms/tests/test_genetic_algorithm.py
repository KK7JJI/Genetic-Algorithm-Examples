
from typing import List
from genetic_algorithms.genetic_algorithm import GeneticAlgorithm
from genetic_algorithms.test_chromosome import TestChromosome
from random import random
import pytest
from itertools import combinations


@pytest.fixture
def ga():

    initial_population: List["TestChromosome"] = [
        TestChromosome.random_instance() for _ in range(10)
    ]

    ga = GeneticAlgorithm(
        initial_population=initial_population,
        threshold=1.0,
        max_generations=100,
        mutation_chance=0.2,
        crossover_chance=0.9,
    )

    return ga


def test_pick_roulette0(ga):

    wheel = [random() for _ in range(0, len(ga._population))]

    assert len(ga._pick_roulette(wheel)) == 2


def test_pick_roulette1(ga):

    wheel = [random() for _ in range(0, len(ga._population))]

    x, y = ga._pick_roulette(wheel)
    assert x in ga._population
    assert y in ga._population


def test_pick_roulette2(ga):

    wheel = [0 for _ in range(0, len(ga._population))]

    for idx in range(0, len(ga._population)):
        wheel[idx] = 1
        x, y = ga._pick_roulette(wheel)
        assert x == ga._population[idx]
        assert y == ga._population[idx]
        wheel[idx] = 0


def test_pick_tournament0(ga):

    assert len(ga._pick_tournament(len(ga._population) // 2)) == 2


def test_pick_tournament1(ga, mocker):
    # tournament returns the first individuals from the population
    # selected with the highest fitness scores.

    # mock random.choices when the module uses "from random import choices"

    def participant_choice():
        result = []
        for i in range(len(ga._population) // 2):
            result.append(ga._population[i])

        return result

    x = [x for x in range(0, len(ga._population) // 2)]
    combos = combinations(x, 2)

    # first build a dictionary for use in ga in lieu of calculating
    # fitness using a Chromosome method for each individual.

    for combo in combos:
        fitness_values = [0 for _ in ga._population]
        fitness_values[combo[0]] = 2
        fitness_values[combo[1]] = 1
        fitness_key = {}

        for i in range(0, len(ga._population)):
            fitness_key[ga._population[i]] = fitness_values[i]

        # ga allows for an injection here.  Production code
        # calls the Chromosome class method "fitness".  We are
        # replacing that with values retrieved via a dictionary.

        ga._fitness_key = lambda x: fitness_key[x]

        # the lambda function here will take an individual from the population
        # and return its value from the dictionary previously assembled.

        # ga code uses the choices function from random.  We'll override
        # that and take the first half of the ga._populiation.

        mocker.patch.object(ga, "_get_participants",
                            return_value=participant_choice())

        x, y = ga._pick_tournament(len(ga._population) // 2)

        assert x == ga._population[combo[0]]
        assert y == ga._population[combo[1]]


def test_pick_tournament_adv(ga, mocker):

    weights = []
    for i in range(0, 2):
        weights.append([0 for _ in range(0, len(ga._population) // 2)])

    # number of weights much equal the number of participants in
    # random.choices.  In order to achieve selection of individuals without
    # replacement individuals are removed from the participants list when
    # selected and so the len of weights must be reduced by one.
    weights[0][2] = 1
    weights[1][1] = 1
    weights[1] = weights[1][0:len(weights[1])-1]

    def participant_choice():
        result = []
        for i in range(len(ga._population) // 2):
            result.append(ga._population[i])

        return result

    mocker.patch.object(ga, "_get_participants",
                        return_value=participant_choice())

    mocker.patch.object(ga, "_weights_pick_one",
                        side_effect=weights)

    x, y = ga._pick_tournament_adv(len(ga._population) // 2)
    assert x == ga._population[2]
    assert y == ga._population[1]


def test_mutate(ga, mocker):

    def random_generator(idx):
        for i in range(len(ga._population)):
            if i == idx:
                yield 0.19
            else:
                yield 0.20

    for idx in range(0, len(ga._population)):
        individual_mocks = [
            mocker.patch.object(ind, "mutate") for ind in ga._population
        ]

        # providing a generator here allows me to adjust the selection of
        # the mutated individual with each pass through the loop.  If I
        # used a list, side_effect would have been calcuated once and
        # been immutable for future passes through the loop.

        mocker.patch("genetic_algorithms.genetic_algorithm.random",
                     side_effect=random_generator(idx))

        ga._mutate()

        for i in range(0, len(ga._population)):
            if i == idx:
                individual_mocks[i].assert_called_once()
            else:
                individual_mocks[i].assert_not_called()
