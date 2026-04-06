# Australia map coloring
from .genetic_algorithm import GeneticAlgorithm
from .csp import CSP, Constraint
from typing import List


class MapColoringConstraint(Constraint[str, str]):

    def __init__(self, place1: str, place2: str):
        self.place1 = place1
        self.place2 = place2

    def satisfied(self, assignment: dict[str, str] = {}) -> bool:
        if self.place1 not in assignment or self.place2 not in assignment:
            return True
        return assignment[self.place1] != assignment[self.place2]


class Australia(CSP):

    def __str__(self):
        for place in self.assignment.keys():
            print(f"Location: {place}, Color: {self.assignment[place]}")


if __name__ == "__main__":
    variables: list[str] = [
        "Western Australia",
        "Northern Territory",
        "South Australia",
        "Queensland",
        "New South Wales",
        "Victoria",
        "Tasmania"
    ]

    domains: dict[str, list[str]] = {}
    for variable in variables:
        domains[variable] = ["red", "green", "blue"]

    CSP.configure(variables, domains)
    CSP.add_constraint(MapColoringConstraint("Western Australia",
                                             "Northern Territory"))
    CSP.add_constraint(MapColoringConstraint("Western Australia",
                                             "South Australia"))
    CSP.add_constraint(MapColoringConstraint("South Australia",
                                             "Northern Territory"))
    CSP.add_constraint(MapColoringConstraint("Queensland",
                                             "Northern Territory"))
    CSP.add_constraint(MapColoringConstraint("Queensland",
                                             "South Australia"))
    CSP.add_constraint(MapColoringConstraint("Queensland",
                                             "New South Wales"))
    CSP.add_constraint(MapColoringConstraint("New South Wales",
                                             "South Australia"))
    CSP.add_constraint(MapColoringConstraint("Victoria",
                                             "South Australia"))
    CSP.add_constraint(MapColoringConstraint("Victoria",
                                             "New South Wales"))
    CSP.add_constraint(MapColoringConstraint("Victoria",
                                             "Tasmania"))
    assignment = {}
    csp = CSP(assignment)

    if __name__ == "__main__":
        initial_population: List[CSP] = \
            [CSP.random_instance() for _ in range(1000)]

    ga: GeneticAlgorithm[CSP] = GeneticAlgorithm(
        initial_population=initial_population,
        threshold=1.0,
        max_generations=100,
        mutation_chance=0.2,
        crossover_chance=0.7,
        selection_type=GeneticAlgorithm.SelectionType.TOURNAMENT)
    result: CSP = ga.run()
    print(result)
