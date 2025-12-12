# https://adventofcode.com/2025/day/7

from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
grid = [list(line) for line in input_file.read_text().splitlines()]
height = len(grid)
width = len(grid[0])

origins = [(0, grid[0].index("S"))]
splitters = set()

for origin in origins:
    row, col = origin

    while True:
        row += 1

        if row == height:
            break

        if grid[row][col] == "^":
            splitters.add((row, col))

            for adj_col in [col - 1, col + 1]:
                if 0 <= adj_col < width and (row, adj_col) not in origins:
                    origins.append((row, adj_col))
            break

print(len(splitters))
