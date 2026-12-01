# https://adventofcode.com/2026/day/1

import math
from collections import Counter
from pathlib import Path

input_file = Path(__file__).parent / "input.txt"

ids = input_file.read_text().splitlines()
most_common = Counter(ids).most_common()

print(math.prod([int(i[0]) for i in most_common[:-4:-1]]))
