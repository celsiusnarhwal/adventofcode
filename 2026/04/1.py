# https://adventofcode.com/2026/day/3

import itertools
import math
import re
from pathlib import Path

from rich.progress import track

input_file = Path(__file__).parent / "input.txt"

components = ["r", "o", "y", "g", "b", "v"]
barcodes = input_file.read_text().splitlines()

total_instructions = 0

for code in track(barcodes, description="Processing barcodes..."):
    regex_code = re.compile("^" + code.replace("?", f"[{''.join(components)}]"))
    instructions = 1

    while True:
        match_found = False

        for permutation in itertools.product(components, repeat=instructions):
            reprinted = "".join(permutation) * math.ceil(len(code) / instructions)

            if regex_code.match(reprinted):
                total_instructions += instructions
                match_found = True
                break

        if match_found:
            break

        instructions += 1


print(total_instructions)
