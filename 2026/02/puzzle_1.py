# https://adventofcode.com/2026/day/2

from pathlib import Path

from llist import sllist

input_file = Path(__file__).parent / "input.txt"

program = input_file.read_text()
waypoints = sllist(["r", "o", "y", "g", "b", "v"])

current_waypoint = waypoints.first
distance = 0

for destination in program:
    has_traveled = False

    while current_waypoint.value != destination or not has_traveled:
        current_waypoint = current_waypoint.next or waypoints.first
        distance += 1
        has_traveled = True

print(distance)
