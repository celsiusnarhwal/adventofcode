# https://adventofcode.com/2025/day/1

from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
rotations = input_file.read_text().split()

dial = 50
password = 0

for rotation in rotations:
    direction = rotation[0]
    distance = int(rotation[1:])

    for i in range(distance):
        if direction == "L":
            dial -= 1
        elif direction == "R":
            dial += 1

        if dial > 99:
            dial = 0

        if dial < 0:
            dial = 99

        if dial == 0:
            password += 1

print(password)
