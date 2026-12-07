# https://adventofcode.com/2026/day/7

import re
from pathlib import Path

input_file = Path(__file__).parent / "input.txt"

manual = {}

for line in input_file.read_text().splitlines():
    location, instruction = line.split(maxsplit=1)
    manual.setdefault(location, []).append(instruction)

# Mapping of locations to coordinates (e.g., {"A": (1606, 13707)})
known_locations = {}


def backtrack_from(location: str):
    """
    Update ``coordinates`` with the the coordinates of the given location and its dependencies.
    """
    for instruction in manual[location]:
        # Locations that must be known before this one
        dependents = re.findall(r"[A-Z]+", instruction)

        # Dependents whose coordinate are not yet known
        unknown_dependents = [d for d in dependents if d not in known_locations]

        # Recursively call ``backtrack_from()`` on all unknown dependents
        for d in unknown_dependents:
            known_locations[location] = backtrack_from(d)

        # One dependent indicates a "from" instruction (e.g., "B is +17,-161 from A")
        if len(dependents) == 1:
            dependent = dependents[0]

            relative_x, relative_y = [
                int(i) for i in re.findall(r"[+-]\d+", instruction)
            ]
            dependent_x, dependent_y = known_locations[dependent]

            known_locations[location] = (
                dependent_x + relative_x,
                dependent_y + relative_y,
            )

        # Two dependents indicates a "between" instruction (e.g., "D is between E and B")
        elif len(dependents) == 2:
            first_dependent_x, first_dependent_y = known_locations[dependents[0]]
            second_dependent_x, second_dependent_y = known_locations[dependents[1]]

            min_x = min(first_dependent_x, second_dependent_x)
            max_x = max(first_dependent_x, second_dependent_x)
            min_y = min(first_dependent_y, second_dependent_y)
            max_y = max(first_dependent_y, second_dependent_y)

            location_x = min_x + ((max_x - min_x) // 2)
            location_y = min_y + ((max_y - min_y) // 2)

            known_locations[location] = (location_x, location_y)

        # No dependents indicates predefined coordinates (e.g., "A is at 10606,13707")
        else:
            known_locations[location] = tuple(
                int(i) for i in re.findall(r"\d+", instruction)
            )


backtrack_from("SHOVEL")

print(known_locations["SHOVEL"])
