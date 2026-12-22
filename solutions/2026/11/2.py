# https://adventofcode.com/2026/day/11
# note: wip

import re
from pathlib import Path

import sympy as sp

input_file = Path(__file__).parent / "example.input.txt"
instructions = input_file.read_text().splitlines()

acc = sp.symbols("acc")
functions = []

for instruction in instructions:
    instruction = re.sub("^acc = ", "", instruction)

    if "if" in instruction:
        operation, condition = instruction.split(" if ")
    else:
        operation = instruction
        condition = "True"

    functions.append(sp.Piecewise((eval(operation), eval(condition)), (0, True)))
    print(functions[-1])

previous_solution = sp.solve(sp.Eq(functions[-1], 2026))

for f in functions[::-1][1:]:
    eqs = []

    for val in previous_solution:
        eqs.append(sp.Eq(f, val))

    print(previous_solution)
    previous_solution = sp.solve(sp.And(*eqs))


print(previous_solution)
