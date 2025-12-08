# https://adventofcode.com/2025/day/8

import itertools
import math
from pathlib import Path


def get_distance(
    origin: list, destination: list
) -> float:
    return math.sqrt(
        (destination[0] - origin[0]) ** 2
        + (destination[1] - origin[1]) ** 2
        + (destination[2] - origin[2]) ** 2
    )


def get_last_connection(jboxes: list) -> tuple:
    circuits = [[jbox] for jbox in jboxes]

    combinations = list(itertools.combinations(jboxes, 2))
    combinations.sort(key=lambda c: get_distance(*c))

    for pair in combinations:
        orig, dest = pair

        existing_circuit_indexes = [
            i for i, c in enumerate(circuits) if orig in c or dest in c
        ]

        if not existing_circuit_indexes:
            circuits.append([orig, dest])
        elif len(existing_circuit_indexes) == 1:
            circuit = circuits[existing_circuit_indexes[0]]

            if orig in circuit and dest not in circuit:
                circuit.append(dest)
            elif dest in circuit and orig not in circuit:
                circuit.append(orig)
        elif len(existing_circuit_indexes) == 2:
            first_circuit_index, second_circuit_index = existing_circuit_indexes
            circuits[first_circuit_index].extend(circuits[second_circuit_index])
            circuits.pop(second_circuit_index)

        if len(circuits) == 1:
            return pair


input_file = Path(__file__).parent / "input.txt"
junction_boxes = [
    [int(i) for i in i.split(",")] for i in input_file.read_text().splitlines()
]
last_connection = get_last_connection(junction_boxes)
print(last_connection[0][0] * last_connection[1][0])
