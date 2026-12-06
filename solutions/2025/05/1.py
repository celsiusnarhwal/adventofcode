# https://adventofcode.com/2025/day/5

from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
ranges, identifiers = input_file.read_text().split("\n\n")
ranges = ranges.split("\n")
identifiers = identifiers.split("\n")

fresh_count = 0

for identifier in identifiers:
    if any(
        int(r.split("-")[0]) <= int(identifier) <= int(r.split("-")[1]) for r in ranges
    ):
        fresh_count += 1

print(fresh_count)
