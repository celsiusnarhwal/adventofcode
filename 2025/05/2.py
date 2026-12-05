# https://adventofcode.com/2025/day/5

from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
ranges = input_file.read_text().split("\n\n")[0].split("\n")
ranges = [[int(i) for i in r.split("-")] for r in ranges]
sorted_ranges = sorted(ranges, key=lambda r: r[0])

merged_ranges = []

for r in sorted_ranges:
    if not merged_ranges:
        merged_ranges.append(r)
    else:
        if r[0] <= merged_ranges[-1][1]:
            merged_ranges[-1][1] = max(merged_ranges[-1][1], r[1])
        else:
            merged_ranges.append(r)

print(sum((r[1] - r[0] + 1) for r in merged_ranges))
