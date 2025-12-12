# https://adventofcode.com/2025/day/3

from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
banks = input_file.read_text().splitlines()

joltages = []

for bank in banks:
    batteries = [int(i) for i in bank]
    powered_batteries = []

    for i in range(-11, 1):
        if i == 0:
            anchor = max(batteries)
            powered_batteries.append(anchor)
        else:
            anchor = max(batteries[:i])
            batteries = batteries[batteries.index(anchor) + 1 :]
            powered_batteries.append(anchor)

    joltages.append(int("".join(str(i) for i in powered_batteries)))

print(sum(joltages))
