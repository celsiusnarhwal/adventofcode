# https://adventofcode.com/2026/day/3

import itertools
from pathlib import Path

import numpy as np

input_file = Path(__file__).parent / "input.txt"


def get_potential_squares(
    p1: tuple[int, int], p2: tuple[int, int]
) -> list[list[tuple[int, int]]]:
    squares = []

    side_vector = [p2[0] - p1[0], p2[1] - p1[1]]
    clockwise = [side_vector[1], -side_vector[0]]
    counterclockwise = [i * -1 for i in clockwise]

    for rotation in clockwise, counterclockwise:
        p3 = (p1[0] + rotation[0], p1[1] + rotation[1])
        p4 = (p2[0] + rotation[0], p2[1] + rotation[1])

        squares.append([p1, p2, p3, p4])

    return squares


def verify_potential_square(*, square: list[tuple[int, int]], grid: np.ndarray) -> bool:
    try:
        return all(point >= 0 for point in np.array(square).flatten()) and all(
            grid[*coords] == "#" for coords in square
        )
    except IndexError:
        return False


grid = []

for row in input_file.read_text().splitlines():
    grid.append(list(row))

grid = np.asarray(grid)

verified_squares = set()

for row_index, row in enumerate(grid):
    trees = [(row_index, col_index) for col_index, i in enumerate(row) if i == "#"]

    for tree_pairs in itertools.combinations(trees, 2):
        for potential_square in get_potential_squares(*tree_pairs):
            if verify_potential_square(square=potential_square, grid=grid):
                potential_square.sort()
                potential_square = str(potential_square)
                verified_squares.add(potential_square)

print(len(verified_squares))
