from functools import lru_cache
from pathlib import Path

input_file = Path(__file__).parent / "input.txt"

output_map = {
    device: outputs.split()
    for device, outputs in [i.split(": ") for i in input_file.read_text().splitlines()]
}


@lru_cache(maxsize=None)
def count_routes(start: str, end: str) -> int:
    if start == end:
        return 1

    return sum(count_routes(output, end) for output in output_map.get(start, []))


first_sequence = (
    count_routes("svr", "dac") * count_routes("dac", "fft") * count_routes("fft", "out")
)

second_sequence = (
    count_routes("svr", "fft") * count_routes("fft", "dac") * count_routes("dac", "out")
)

print(first_sequence + second_sequence)
