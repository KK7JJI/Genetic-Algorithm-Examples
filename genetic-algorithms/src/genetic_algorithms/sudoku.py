# The genetic algorithm won't solve this in a reasonable
# amount of time.  I think you would do as well to setup
# a random puzzle generator and test each to see if it
# matches the problem constraints.

from .genetic_algorithm import GeneticAlgorithm
from .csp import CSP, Constraint
from typing import List, Dict, Tuple


class Location:
    def __init__(self, location: Tuple[int, int]) -> None:
        self.row: int = location[0]
        self.column: int = location[1]
        self.location_ID: int = hash((self.row, self.column))
        return

    def __str__(self):
        return "row={}, col={}".format(self.row, self.column)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Location):
            return False
        return self.location_ID == other.location_ID

    def __hash__(self):
        return self.location_ID


class SudokuConstraints(Constraint[int, int]):
    def __init__(self, variables: List[int]) -> None:
        self.variables = variables
        return

    def satisfied(self, assignment: Dict[int, int]) -> bool:
        assign: set[int] = set()
        # possible_values = [1,2,3,4,5,6,7,8,9]

        # for item in my_list:
        #     if item in assign:
        #         duplicates.add(item)
        #     else:
        #         assign.add(item)

        # variables subject to the current constraint
        for var in self.variables:
            if var in assignment.keys():
                if assignment[var] in assign:
                    return False
                else:
                    assign.add(assignment[var])

        return True


def pairs(left: Tuple[str, ...] | str,
          right: Tuple[str, ...] | str) -> List[Tuple[str, ...]]:
    combos: List[Tuple[str, ...]] = []
    for x in list(left):
        for y in list(right):
            combos.append((x, y))

    return combos


def constraint_grids() -> None:
    grid_squares: List[Tuple[str, ...]]
    grid_squares = pairs(("012", "345", "678"), ("012", "345", "678"))
    '9 - 3x3 blocks.'
    i = 0
    for grid in grid_squares:
        variables: List[int] = []
        left, right = grid
        grid_pairs: List[Tuple[str, ...]]
        grid_pairs = pairs(left, right)
        for grid_pair in grid_pairs:
            loc = Location((int(grid_pair[0]), int(grid_pair[1])))
            variables.append(hash(loc))

        CSP.add_constraint(SudokuConstraints(variables))
        i += 1


def constraint_rows():
    '9 - rows.'
    for row in range(9):
        variables: List[int] = []
        for col in range(9):
            loc = Location((row, col))
            variables.append(hash(loc))

        CSP.add_constraint(SudokuConstraints(variables))


def constraint_cols():
    '9 - rows.'
    for col in range(9):
        variables: List[int] = []
        for row in range(9):
            loc = Location((row, col))
            variables.append(hash(loc))

        CSP.add_constraint(SudokuConstraints(variables))


def domains(locations: List[int],
            fixed_values: Dict[int, int]) -> Dict[int, List[int]]:

    possible_values: Dict[int, List[int]] = {}
    for location in locations:
        possible_values[location] = [x for x in range(1, 10)]

    for value in fixed_values.keys():
        possible_values[value] = [fixed_values[value]]

    return possible_values


def print_solution(solution: Dict[int, int]):
    grid: List[List[str]] = []
    for row in range(9):
        grid_row: List[str] = []
        for col in range(9):
            grid_row.append(str(solution[hash((row, col))]))
        grid.append(grid_row)

    for row in grid:
        print("".join(row))


if __name__ == "__main__":

    locations: List[int] = []
    for row in range(0, 9):
        for col in range(0, 9):
            locations.append(hash((row, col)))

    puzzle = [
     "..5.32...",
     "7........",
     "..97.....",
     "1...8.2..",
     "3...1.6..",
     ".6....9.3",
     "...87..4.",
     ".5..4.7.6",
     "..3..6..."
    ]

    fixed_values: Dict[int, int] = {}
    i = 0
    for row in puzzle:
        j = 0
        for col in list(row):
            if col == ".":
                pass
            else:
                fixed_values[hash((i, j))] = int(col)
            j += 1
        i += 1

    possible_values = domains(locations, fixed_values)

    CSP.configure(locations, possible_values)
    constraint_grids()
    constraint_cols()
    constraint_rows()

    assignment = {}
    csp = CSP(assignment)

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
