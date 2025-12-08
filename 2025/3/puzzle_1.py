# https://adventofcode.com/2025/day/3

from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
banks = input_file.read_text().splitlines()

joltages = []

for bank in banks:
    batteries = [int(i) for i in bank]

    first_max = max(batteries[:-1])
    first_max_index = batteries.index(first_max)
    second_max = max(batteries[first_max_index + 1 :])

    joltages.append(int(f"{first_max}{second_max}"))

print(sum(joltages))
