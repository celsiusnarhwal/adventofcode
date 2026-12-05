# https://adventofcode.com/2025/day/12

from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
sections = input_file.read_text().split("\n\n")

grids = []  # format: (l, w, [shape_requirements])

for grid_def in sections.pop().splitlines():
    dimensions, shape_indexes = grid_def.split(": ")
    grids.append(
        (
            *[int(i) for i in dimensions.split("x")],
            [int(i) for i in shape_indexes.split()],
        )
    )

solvable = 0

for grid in grids:
    length, width, presents = grid

    if sum(presents) * 9 <= length * width:
        solvable += 1

print(solvable)
