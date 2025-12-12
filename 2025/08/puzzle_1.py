# https://adventofcode.com/2025/day/8

import itertools
import math
from pathlib import Path


def get_distance(origin: list, destination: list) -> float:
    return math.sqrt(
        (destination[0] - origin[0]) ** 2
        + (destination[1] - origin[1]) ** 2
        + (destination[2] - origin[2]) ** 2
    )


input_file = Path(__file__).parent / "input.txt"

jboxes = [[int(i) for i in i.split(",")] for i in input_file.read_text().splitlines()]

combinations = list(itertools.combinations(jboxes, 2))
combinations.sort(key=lambda c: get_distance(*c))

circuits = []

for pair in combinations[:1000]:
    orig, dest = pair

    existing_circuit_indexes = [
        i for i, c in enumerate(circuits) if orig in c or dest in c
    ]

    if not existing_circuit_indexes:
        circuits.append([orig, dest])
    elif len(existing_circuit_indexes) == 1:
        circuit = circuits[existing_circuit_indexes[0]]

        if orig not in circuit:
            circuit.append(orig)

        if dest not in circuit:
            circuit.append(dest)
    elif len(existing_circuit_indexes) == 2:
        first_circuit_index, second_circuit_index = existing_circuit_indexes
        circuits[first_circuit_index].extend(circuits[second_circuit_index])
        circuits.pop(second_circuit_index)

circuits_by_length = sorted(circuits, key=len, reverse=True)
print(math.prod([len(circuit) for circuit in circuits_by_length[:3]]))
