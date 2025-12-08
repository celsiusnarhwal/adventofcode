# https://adventofcode.com/2025/day/2

from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
id_ranges = input_file.read_text().split(",")

invalid_ids = []

for id_range in id_ranges:
    start, end = id_range.split("-")

    for identifier in range(int(start), int(end) + 1):
        id_length = len(str(identifier))

        if id_length % 2 == 0:
            center = int(id_length / 2)

            first_half = str(identifier)[:center]
            second_half = str(identifier)[center:]

            if first_half == second_half:
                invalid_ids.append(identifier)

print(sum(invalid_ids))
