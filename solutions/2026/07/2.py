# https://adventofcode.com/2026/day/7

import itertools
import re
from pathlib import Path

import sympy as sp
from rich.progress import track
from rich.status import Status

input_file = Path(__file__).parent / "input.txt"


def get_matrix_symbol(loc: str) -> sp.MatrixSymbol:
    return sp.Matrix([*sp.symbols(f"{loc}_0:2")])


manual = {}

for line in input_file.read_text().splitlines():
    location, instruction = line.split(maxsplit=1)
    manual.setdefault(location, []).append(instruction)

# Mapping of locations to SymPy equations
equation_map = {}

for location, instructions in track(manual.items(), "Generating equations..."):
    for instruction in instructions:
        dependencies = re.findall(r"[A-Z]+", instruction)
        location_symbol = get_matrix_symbol(location)

        # For one dependency, location = (relative_x + relative_y) + dependency
        if len(dependencies) == 1:
            dep_symbol = get_matrix_symbol(dependencies[0])
            relative_x, relative_y = [
                int(i) for i in re.findall(r"[+-]\d+", instruction)
            ]
            eq = sp.Eq(
                location_symbol, sp.Matrix([relative_x, relative_y]) + dep_symbol
            )

        # For two dependencies, location = (dep_a + dep_b) / 2
        elif len(dependencies) == 2:
            dep_symbol_a = get_matrix_symbol(dependencies[0])
            dep_symbol_b = get_matrix_symbol(dependencies[1])
            eq = sp.Eq(location_symbol, (dep_symbol_a + dep_symbol_b) / 2)

        # For zero dependencies, location = (x, y)
        else:
            x, y = [int(i) for i in re.findall(r"\d+", instruction)]
            eq = sp.Eq(location_symbol, sp.Matrix([x, y]))

        equation_map.setdefault(location, []).append(eq)


# Solve all equations (this takes a long time)
with Status("Solving equations..."):
    solution = sp.solve(itertools.chain.from_iterable(equation_map.values()))

# Get the value for X
x0, x1 = get_matrix_symbol("X")

print((solution[x0], solution[x1]))
