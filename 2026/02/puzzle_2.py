# https://adventofcode.com/2026/day/2

from pathlib import Path

from llist import sllist

input_file = Path(__file__).parent / "input.txt"

program = list(input_file.read_text())
waypoints = sllist(["r", "o", "y", "g", "b", "v"])


def get_inter_waypoint_distance(origin: str, destination: str) -> int:
    current = next((w for w in waypoints.iternodes() if w.value == origin))
    distance = 0

    while current.value != destination or not distance:
        distance += 1
        current = current.next or waypoints.first

    return distance


current_waypoint = waypoints.first
distance = 0


while program:
    next_instruction, distance_to = max(
        [
            (
                instruction,
                get_inter_waypoint_distance(current_waypoint.value, instruction),
            )
            for instruction in set(program)
        ],
        key=lambda v: v[1],
    )

    for _ in range(distance_to):
        current_waypoint = current_waypoint.next or waypoints.first

    distance += distance_to

    program.remove(next_instruction)


print(distance)
