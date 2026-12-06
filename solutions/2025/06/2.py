# https://adventofcode.com/2025/day/6

import math
from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
lines = [list(line) for line in input_file.read_text().splitlines()]
normalized_line_length = max(len(line) for line in lines)

for line in lines:
    while len(line) < normalized_line_length:
        line.append("")

problems = [[]]

for i in range(-1, -normalized_line_length - 1, -1):
    item = "".join(line[i] for line in lines).replace(" ", "")

    if not item:
        continue

    if item[-1] in ["+", "*"]:
        problems[-1].extend([item[:-1], item[-1]])
        problems.append([])
    else:
        problems[-1].append(item)

problems.pop()

total = 0

for problem in problems:
    problem = [*[int(i) for i in problem[:-1]], problem[-1]]
    answer = 0

    if problem[-1] == "+":
        answer = sum(problem[:-1])
    elif problem[-1] == "*":
        answer = math.prod(problem[:-1])

    total += answer

print(total)
