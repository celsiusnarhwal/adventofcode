# https://adventofcode.com/2026/day/3

import itertools
from pathlib import Path

input_file = Path(__file__).parent / "input.txt"

barcode = input_file.read_text().replace("\n", "")
total_instructions = 0

length = 1
solution_found = False

while True:
    grid = []

    for chunk in itertools.batched(barcode, length):
        chunk = list(chunk)

        if grid:
            while len(chunk) < len(grid[0]):
                chunk.append("?")

        grid.append(list(chunk))

    for col in zip(*grid):
        sanitized = "".join(col).replace("?", "")

        if sanitized and len(set(sanitized)) != 1:
            break
    else:
        total_instructions += length
        solution_found = True

    if solution_found:
        break

    length += 1

print(total_instructions)
