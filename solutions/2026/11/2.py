# https://adventofcode.com/2026/day/11


import re
from pathlib import Path

import sympy as sp
from rich.status import Status

input_file = Path(__file__).parent / "input.txt"


def get_values(vs, eq, cond) -> list[tuple[int, int]]:
    new_values = []

    for v in vs:
        solved_v = sorted(tuple(eq.subs(x, i) for i in v))

        if cond:
            limit = int(re.findall(r"-?\d+", cond)[0])

            if ">" in cond:
                potential_pair_a = (max(solved_v[0], limit + 1), solved_v[1])
                potential_pair_b = (v[0], min(v[1], limit))
            else:
                potential_pair_a = (solved_v[0], min(solved_v[1], limit - 1))
                potential_pair_b = (max(v[0], limit), v[1])

            for pp in [potential_pair_a, potential_pair_b]:
                if pp[0] <= pp[1]:
                    new_values.append(pp)

        else:
            new_values.append(tuple(solved_v))

    merged = []
    new_values.sort()

    for v in new_values:
        if merged and v[0] <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(v[1], merged[-1][1]))
        else:
            merged.append(v)

    return merged


instructions = input_file.read_text().splitlines()


acc, x = sp.symbols("acc x")
equations = []

for index, instruction in enumerate(instructions[::-1]):
    instruction = re.sub(r"^acc = ", "", instruction)

    if "if" in instruction:
        operation, condition = instruction.split(" if ")
    else:
        operation = instruction
        condition = None

    equation = sp.solve(sp.Eq(x, eval(operation)), acc)[0]

    equations.append((equation, condition))

values = [(2026, 2026)]

with Status(f"Processing instruction 1/{len(equations)}") as status:
    for index, equation in enumerate(equations):
        status.update(f"Processing instruction {index + 1}/{len(equations)}...")

        values = get_values(values, *equation)

print(sum([v[1] - v[0] + 1 for v in values]))
