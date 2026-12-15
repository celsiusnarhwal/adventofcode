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


def backtrack_from(loc: str) -> None:
    """
    Update ``known_location`` with the coordinates of the given location and its dependencies.
    """
    for inst in manual[loc]:
        # Locations that must be known before this one
        dependencies = re.findall(r"[A-Z]+", inst)

        # Dependencies whose coordinate are not yet known
        unknown_dependencies = [d for d in dependencies if d not in known_locations]

        # Recursively call ``backtrack_from()`` on all unknown dependencies
        for d in unknown_dependencies:
            backtrack_from(d)

        # One dependency indicates a "from" instruction (e.g., "B is +17,-161 from A")
        if len(dependencies) == 1:
            dep = dependencies[0]

            relative_x, relative_y = [int(i) for i in re.findall(r"[+-]\d+", inst)]
            dep_x, dep_y = known_locations[dep]

            known_locations[loc] = (
                dep_x + relative_x,
                dep_y + relative_y,
            )

        # Two dependencies indicates a "between" instruction (e.g., "D is between E and B")
        elif len(dependencies) == 2:
            first_dep_x, first_dep_y = known_locations[dependencies[0]]
            second_dep_x, second_dep_y = known_locations[dependencies[1]]

            min_x = min(first_dep_x, second_dep_x)
            max_x = max(first_dep_x, second_dep_x)
            min_y = min(first_dep_y, second_dep_y)
            max_y = max(first_dep_y, second_dep_y)

            location_x = min_x + ((max_x - min_x) // 2)
            location_y = min_y + ((max_y - min_y) // 2)

            known_locations[loc] = (location_x, location_y)

        # No dependencies indicates predefined coordinates (e.g., "A is at 10606,13707")
        else:
            known_locations[loc] = tuple(int(i) for i in re.findall(r"\d+", inst))


backtrack_from("SHOVEL")

print(known_locations["SHOVEL"])
