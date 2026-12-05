# https://adventofcode.com/2025/day/9

import itertools
from pathlib import Path

from shapely.geometry import Polygon, box


def get_area(p1, p2):
    return (abs(p1[0] - p2[0]) + 1) * (abs(p1[1] - p2[1]) + 1)


input_file = Path(__file__).parent / "input.txt"

red_tiles = [
    [int(i) for i in i.split(",")] for i in input_file.read_text().splitlines()
]

polygon = Polygon(red_tiles)

if not polygon.is_valid:
    polygon = polygon.buffer(0)

corner_pairs = list(itertools.combinations(red_tiles, 2))
corner_pairs.sort(key=lambda p: get_area(*p), reverse=True)

for point_1, point_2 in corner_pairs:
    min_x, max_x = sorted((point_1[0], point_2[0]))
    min_y, max_y = sorted((point_1[1], point_2[1]))

    rectangle = box(min_x, min_y, max_x, max_y)

    if polygon.covers(rectangle):
        area = get_area(point_1, point_2)
        print(area)
        break
