from .genetic_algorithm import GeneticAlgorithm
from .csp import CSP, Constraint
from typing import List, Dict, Tuple, Any, Callable
from itertools import permutations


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
                result[i].append(assignment[int(grid_pair[0])][int(grid_pair[1])])

            i += 1

        return result


if __name__ == "__main__":

    variables = list(range(9))
    perms = list(permutations(list(range(10))))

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

    my_domains = {}
    j = 0
    for row in puzzle:
        perms = list(permutations(list(range(10))))
        i = 0
        for col in row:
            if col == ".":
                pass
            else:
                perms = [perm for perm in perms if perm[i] == int(col)]

            i += 1
        my_domains[j] = perms
        j += 1

    # variables are [0-9], one for each row.
    # domains are lists of possible permuations for each row which
    # satisfy initial puzzle constraints.

    CSP.configure(variables, my_domains)
    CSP.add_constraint(SudokuConstraints())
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
