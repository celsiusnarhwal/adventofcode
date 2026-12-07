# https://adventofcode.com/2026/day/7

import re
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

input_file = Path(__file__).parent / "input.txt"


def get_matrix_symbol(location: str) -> sp.MatrixSymbol:
    return sp.Matrix([*sp.symbols(f"{location}_0:2")])


manual = {}

for line in input_file.read_text().splitlines():
    location, instruction = line.split(maxsplit=1)
    manual.setdefault(location, []).append(instruction)

# Mapping of locations to SymPy equations
equation_map = {}

for location, instructions in manual.items():
    for instruction in instructions:
        dependents = re.findall(r"[A-Z]+", instruction)
        location_symbol = get_matrix_symbol(location)

        # For one dependent, location = (relative_x + relative_y) + dependent
        if len(dependents) == 1:
            dependent_symbol = get_matrix_symbol(dependents[0])
            relative_x, relative_y = [
                int(i) for i in re.findall(r"[+-]\d+", instruction)
            ]
            eq = sp.Eq(
                location_symbol, sp.Matrix([relative_x, relative_y]) + dependent_symbol
            )

        # For two dependents, location = (dependent_a + dependent_b) / 2
        elif len(dependents) == 2:
            dependent_symbol_a = get_matrix_symbol(dependents[0])
            dependent_symbol_b = get_matrix_symbol(dependents[1])
            eq = sp.Eq(location_symbol, (dependent_symbol_a + dependent_symbol_b) / 2)

        # For zero dependents, location = (x, y)
        else:
            x, y = [int(i) for i in re.findall(r"\d+", instruction)]
            eq = sp.Eq(location_symbol, sp.Matrix([x, y]))

        equation_map.setdefault(location, []).append(eq)


all_equations = []

for eqs in equation_map.values():
    all_equations.extend(eqs)

# Solve all equations
solution = sp.solve(all_equations)

# Get the value for X
x0, x1 = get_matrix_symbol("X")

print(solution[x0], solution[x1])
