# https://adventofcode.com/2025/day/9

import itertools
from pathlib import Path


def get_area(a: list[int], b: list[int]) -> int:
    length_ends = sorted([a[0], b[0]])
    width_ends = sorted([a[1], b[1]])

    length = (length_ends[1] - length_ends[0]) + 1
    width = (width_ends[1] - width_ends[0]) + 1

    return length * width


input_file = Path(__file__).parent / "input.txt"

tiles = [[int(i) for i in i.split(",")] for i in input_file.read_text().splitlines()]
tile_pairs = list(itertools.combinations(tiles, 2))
tile_pairs.sort(key=lambda c: get_area(*c))

print(get_area(*tile_pairs[-1]))
