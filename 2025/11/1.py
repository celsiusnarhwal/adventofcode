# https://adventofcode.com/2025/day/11

from pathlib import Path

input_file = Path(__file__).parent / "input.txt"

output_map = {
    device: outputs.split()
    for device, outputs in [i.split(": ") for i in input_file.read_text().splitlines()]
}

queue = ["you"]
routes = 0

while queue:
    device = queue.pop()

    if output_map[device][0] == "out":
        routes += 1
    else:
        queue.extend(output_map[device])

print(routes)
