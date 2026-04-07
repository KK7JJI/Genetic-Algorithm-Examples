# This doesn't get to a solution in a reasonable time.

from .genetic_algorithm import GeneticAlgorithm
from .csp import CSP, Constraint
from typing import List, Dict, Tuple, Any, Callable
from itertools import permutations, product


class SudokuConstraints(Constraint[int, int]):

    def satisfied(self, assignment: Dict[int, List[int]]) -> Tuple[int, int]:
        result_rows = self.check_puzzle_groups(assignment, self.grid_rows)
        result_cols = self.check_puzzle_groups(assignment, self.grid_cols)
        result_squares = self.check_puzzle_groups(assignment,
                                                  self.grid_squares)

        passed = (result_rows[0] + result_cols[0] + result_squares[0])
        total = (result_rows[1] + result_cols[1] + result_squares[1])
        return (passed, total)

    def check_puzzle_groups(self, assignment: Dict[Any, List[Any]],
                            get_puzzle_groups: Callable) -> Tuple[int, int]:

        # puzzle groups are stored in dictionaries with keys 0 - 8
        # each indicating a row, column, or 3x3 square on the sudoku
        # puzzle.  "Satisfied" means an individual group contains the
        # numbers 0-9 in any order with no repeats.

        satisfied = 0
        total = 0

        puzzle_groups = get_puzzle_groups(assignment)
        for group_values in puzzle_groups.values():

            result = True
            while len(group_values) > 0:
                num = group_values[0]
                group_values.remove(num)
                # check for duplication
                if num in group_values:
                    result = False

            if result:
                satisfied += 1
            total += 1

        return (satisfied, total)

    def grid_rows(self,
                  assignment: Dict[int, List[int]]
                  ) -> Dict[int, List[int]]:
        # result is a dictionary of puzzle rows
        result = {}

        for row in range(9):
            result[row] = []
            for col in range(9):
                result[row].append(assignment[row][col])

        return result

    def grid_cols(self,
                  assignment: Dict[int, List[int]]
                  ) -> Dict[int, List[int]]:
        # result is a dictionary of puzzle columns
        result = {}

        for col in range(9):
            result[col] = []
            for row in range(9):
                result[col].append(assignment[row][col])
        return result

    def grid_squares(self, assignment) -> Dict[int, List[int]]:

        def pairs(left: Tuple[str, ...] | str,
                  right: Tuple[str, ...] | str) -> List[Tuple[str, ...]]:
            combos: List[Tuple[str, ...]] = []
            for x in list(left):
                for y in list(right):
                    combos.append((x, y))

            return combos

        # result is a dictionary of puzzle squares
        result = {}
        grid_squares: List[Tuple[str, ...]]
        grid_squares = pairs(("012", "345", "678"), ("012", "345", "678"))

        i = 0
        for grid_square in grid_squares:
            left, right = grid_square
            grid_pairs: List[Tuple[str, ...]]
            grid_pairs = pairs(left, right)
            result[i] = []
            for grid_pair in grid_pairs:
                result[i].append(
                    assignment[int(grid_pair[0])][int(grid_pair[1])])

            i += 1

        return result


if __name__ == "__main__":

    variables = list(range(9))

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

    # decode puzzle hints
    i = 0
    j = 0
    hints = {}
    for row in puzzle:
        j = 0
        for col in row:
            if col == '.':
                pass
            else:
                hints[(i, j)] = col

            j += 1
        i += 1

    my_domains = {}
    i = 0
    for row in puzzle:
        my_domains[i] = list(permutations(list(range(1, 10))))
        i += 1

    # narrow domain by rows and columns
    for hint in hints.keys():
        perms = my_domains[hint[0]]
        filter_perms = []
        perms = [perm for perm in perms if perm[hint[1]] == int(hints[hint])]
        my_domains[hint[0]] = perms

        for i in range(9):
            if i == hint[0]:
                pass
            else:
                perms = my_domains[i]
                perms = [perm for perm in perms
                         if perm[hint[1]] != int(hints[hint])]
                my_domains[i] = perms

    grids = []
    for i in range(3):
        for j in range(3):
            rows = tuple(range(i*3, i*3+3))
            cols = tuple(range(j*3, j*3+3))
            grids.append(list(product(rows, cols)))

    for hint in hints.keys():
        for grid in grids:
            if hint in grid:
                for coord in grid:
                    if coord[0] == hint[0] and coord[1] == hint[1]:
                        pass
                    else:
                        perms = my_domains[coord[0]]
                        perms = [perm for perm in perms
                                 if perm[coord[1]] != int(hints[hint])]
                        my_domains[coord[0]] = perms

    for key in my_domains.keys():
        print(f"key: {key}, perms = {len(my_domains[key])}")

    # variables are [0-9], one for each row.
    # domains are lists of possible permuations for each row which
    # satisfy initial puzzle constraints.

    CSP.configure(variables, my_domains)
    CSP.add_constraint(SudokuConstraints())
    assignment = {}
    csp = CSP(assignment)

    initial_population: List[CSP] = \
        [CSP.random_instance() for _ in range(10)]

    ga: GeneticAlgorithm[CSP] = GeneticAlgorithm(
        initial_population=initial_population,
        threshold=1.0,
        max_generations=100,
        mutation_chance=0.9,
        crossover_chance=0.1,
        selection_type=GeneticAlgorithm.SelectionType.TOURNAMENT)
    result: CSP = ga.run()
    print(result)
