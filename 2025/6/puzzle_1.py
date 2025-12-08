# https://adventofcode.com/2025/day/6

import math
import re
from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
problems = [
    re.split("\s+", line.lstrip()) for line in input_file.read_text().splitlines()
]

total = 0

for problem in zip(*problems):
    problem = [*[int(i) for i in problem[:-1]], problem[-1]]
    answer = 0

    if problem[-1] == "+":
        answer = sum(problem[:-1])
    elif problem[-1] == "*":
        answer = math.prod(problem[:-1])

    total += answer

print(total)
