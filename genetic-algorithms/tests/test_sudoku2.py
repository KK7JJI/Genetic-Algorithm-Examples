import pytest
from genetic_algorithms.csp import Constraint, CSP
from genetic_algorithms.genetic_algorithm import GeneticAlgorithm, Chromosome
from genetic_algorithms.sudoku2 import SudokuConstraints
from random import choice, choices
from itertools import permutations

@pytest.fixture
def csp():
    variables = [x for x in range(0, 9)]
    perm = [x for x in range(1, 10)]
    perms = list(permutations(perm))
    var_domains = {}
    for var in variables:
        var_domains[var] = perms

    CSP.configure(variables, var_domains)
    CSP.add_constraint(SudokuConstraints())

    assignment = {}
    return CSP(assignment)

def test_grid_rows(csp):
    # get grid coordinates for sudoku rows
    lst = [x for x in range(1,10)]
    assignment = {}
    for i in range(9):
        assignment[i] = lst

    result = CSP.all_constraints[0].grid_rows(assignment)

    for result_value in result.values():
        assert result_value == lst

def test_grid_cols(csp):
    lst = [x for x in range(1,10)]
    assignment = {}
    for i in range(9):
        assignment[i] = [i+1]*9

    result = CSP.all_constraints[0].grid_cols(assignment)

    for result_value in result.values():
        assert result_value == lst

def test_grid_squares(csp):
    lst = [x for x in range(1, 10)]

    pattern = []
    pattern.append([1, 2, 3]*3)
    pattern.append([4, 5, 6]*3)
    pattern.append([7, 8, 9]*3)

    assignment = {}
    pat = 0
    for i in range(9):
        assignment[i] = pattern[pat]
        pat = (pat + 1) % 3

    result = CSP.all_constraints[0].grid_squares(assignment)

    for result_value in result.values():
        assert result_value == lst


def test_check_puzzle_groups_rows(csp):

    constraint = CSP.all_constraints[0]
    lst = [x for x in range(1,10)]
    assignment = {}
    for i in range(9):
        assignment[i] = lst

    assignment[0] = [1, 1, 2, 3, 4, 5, 6, 7, 8]

    satisfied, total = constraint.check_puzzle_groups(
        assignment,
        constraint.grid_rows
        )

    assert satisfied == 8
    assert total == 9


def test_check_puzzle_groups_cols(csp):

    constraint = CSP.all_constraints[0]

    assignment = {}
    for i in range(9):
        assignment[i] = [i+1]*9

    # duplicate 8 in column 8
    assignment[8] = [9, 9, 9, 9, 9, 9, 9, 9, 8]
    satisfied, total = constraint.check_puzzle_groups(
        assignment,
        constraint.grid_cols
        )

    assert satisfied == 8
    assert total == 9


def test_check_puzzle_groups_squares(csp):

    constraint = CSP.all_constraints[0]

    pattern = []
    pattern.append([1, 2, 3]*3)
    pattern.append([4, 5, 6]*3)
    pattern.append([7, 8, 9]*3)

    assignment = {}
    pat = 0
    for i in range(9):
        assignment[i] = pattern[pat]
        pat = (pat + 1) % 3

    # duplicate 1 in grid square 4
    assignment[5] = [7, 8, 9, 7, 8, 9, 7, 8, 1]

    satisfied, total = constraint.check_puzzle_groups(
        assignment,
        constraint.grid_squares
        )

    assert satisfied == 8
    assert total == 9


def test_satisied(csp, mocker):
    obj = CSP.all_constraints[0]

    return_values = [
        [3, 9],
        [6, 9],
        [9, 9]
    ]
    mocker.patch.object(obj, "check_puzzle_groups",
                        side_effect = return_values)

    satisfied, total = obj.satisfied({})
    assert satisfied == 18
    assert total == 27

