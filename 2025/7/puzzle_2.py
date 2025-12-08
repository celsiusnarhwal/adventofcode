# https://adventofcode.com/2025/day/7

from pathlib import Path
from typing import TypedDict


class Cell(TypedDict):
    data: str
    value: int


input_file = Path(__file__).parent / "input.txt"
grid = [list(line) for line in input_file.read_text().splitlines()]
height = len(grid)
width = len(grid[0])

for row in range(height):
    for col in range(width):
        value = 1 if grid[row][col] == "S" else 0
        grid[row][col] = Cell(data=grid[row][col], value=value)

for row in range(height):
    for col in range(width):
        if row + 1 < height:
            if grid[row + 1][col]["data"] == ".":
                grid[row + 1][col]["value"] += grid[row][col]["value"]
            elif grid[row + 1][col]["data"] == "^":
                for adj_col in [col - 1, col + 1]:
                    if 0 <= adj_col < width:
                        grid[row + 1][adj_col]["value"] += grid[row][col]["value"]

print(sum(cell["value"] for cell in grid[-1]))
