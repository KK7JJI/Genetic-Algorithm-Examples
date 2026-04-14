from __future__ import annotations
from typing import Tuple, Any, List, Dict, ClassVar, Generic, TypeVar
from .chromosome import Chromosome
from random import choices, choice

DOM = TypeVar("DOM")
VAR = TypeVar("VAR")
T = TypeVar("T", bound=Chromosome)


class Constraint(Generic[VAR, DOM]):

    # assignment is a dictionary key = variable
    # value = well a value from a domain of values.
    def satisfied(self, assignment: dict[Any, List[Any]]) -> Tuple[int, int]:
        ...


class CSP(Chromosome):

    all_variables: ClassVar[List[Any] | None] = None
    all_domains: ClassVar[Dict[Any, List[Any]] | None] = None
    all_constraints: ClassVar[List[Constraint[Any, Any]] | None] = None
    indicies: list[int] = []

    def __init__(self, assignment) -> None:
        self.assignment: Dict[Any, Any] = assignment

    def fitness(self) -> float:
        if not self.all_constraints:
            raise ValueError("Missing constraints.")

        total_passed = 0
        total_constraints = 0
        for constraint in self.all_constraints:
            passed, total = constraint.satisfied(self.assignment)
            total_passed += passed
            total_constraints += total
        return float(total_passed) / float(total_constraints)

    @classmethod
    def add_constraint(cls, constraint: Constraint[Any, Any]):
        if not cls.all_constraints:
            cls.all_constraints = []

        cls.all_constraints.append(constraint)

    @classmethod
    def random_instance(cls) -> CSP:
        if cls.all_variables is None or cls.all_domains is None:
            raise ValueError("CSP not configured")

        assignment: Dict[Any, Any] = {}
        for var in cls.all_variables:
            assignment[var] = choices(cls.all_domains[var], k=1)[0]

        return CSP(assignment)

    @classmethod
    def configure(cls, variables: List[Any], domains: Dict[Any, List[Any]]):
        cls.all_variables = variables
        cls.all_domains = domains
        cls.indicies = list(range(0, len(cls.all_variables)))

        for var in cls.all_domains:
            if var not in cls.all_domains.keys():
                raise KeyError(f"variable:{var} was not found in "
                               "domain dictionary.")

    def crossover(self: CSP, other: CSP) -> Tuple[CSP, CSP]:
        if self.all_variables is None or self.all_domains is None:
            raise ValueError("CSP not configured")

        cnt = len(self.assignment) // 2
        vars = [" "]
        var = " "
        for i in range(0, cnt):
            while var in vars:
                var = self.all_variables[choice(self.indicies)]
            vars.append(var)
            temp = self.assignment[var]
            self.assignment[var] = other.assignment[var]
            other.assignment[var] = temp
        return self, other

    def mutate(self) -> None:
        if self.all_variables is None or self.all_domains is None:
            raise ValueError("CSP not configured")

        var = self.all_variables[choice(self.indicies)]
        self.assignment[var] = \
            choice(self.all_domains[var])

    def __str__(self):
        msg = []
        for var in self.assignment.keys():
            msg.append(f"var: {var}, result: {self.assignment[var]}")
        return "\n".join(msg)
