# https://adventofcode.com/2026/day/11

from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
instructions = input_file.read_text().splitlines()

acc = 2026

for instruction in instructions:
    if "if" in instruction:
        instruction += " else acc"

    exec(instruction)

print(acc)
