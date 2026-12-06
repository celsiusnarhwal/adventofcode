# https://adventofcode.com/2026/day/4
import itertools
from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
buttons = input_file.read_text().split()


def press_button(btn: str, num: int) -> int:
    btn = btn.strip("[]")

    if btn.startswith("*"):
        multiplier = int(btn.lstrip("*"))
        return num * multiplier
    elif btn.startswith("/"):
        divisor = int(btn.lstrip("/"))
        return num // divisor
    elif "->" in btn:
        return int(str(num).replace(*btn.split("->")))
    elif btn == "oct":
        return int(oct(num)[2:])
    elif btn == "bksp":
        if result := str(num)[:-1]:
            return int(result)

        return 0
    else:
        return int(str(num) + btn) if num else int(btn)


results = set()

for sequence in itertools.product(buttons, repeat=3):
    number = 0

    for button in sequence:
        number = press_button(button, number)

    results.add(number)

print(sum(results))
