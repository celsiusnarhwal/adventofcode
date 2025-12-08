# https://adventofcode.com/2025/day/2

import re
from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
id_ranges = input_file.read_text().split(",")

invalid_ids = set()

for id_range in id_ranges:
    start, end = id_range.split("-")

    for identifier in range(int(start), int(end) + 1):
        subnumbers = [str(identifier)[:i] for i in range(1, len(str(identifier)) + 1)]

        for subnumber in subnumbers:
            if int(subnumber) != identifier and re.match(
                rf"({subnumber})+$", str(identifier)
            ):
                invalid_ids.add(identifier)

print(sum(invalid_ids))
