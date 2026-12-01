# https://adventofcode.com/2026/day/1

import math
from collections import Counter
from pathlib import Path

ids = Path(__file__).parent.joinpath("1.input.txt").read_text().splitlines()
most_common = Counter(ids).most_common()

print(math.prod([int(i[0]) for i in most_common[:-4:-1]]))
