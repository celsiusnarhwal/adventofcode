# https://adventofcode.com/2026/day/4
import itertools
from pathlib import Path

input_file = Path(__file__).parent / "input.txt"
buttons = input_file.read_text().split()


def press_button(btn: str, num: int) -> int | None:
    btn = btn.strip("[]")

    if btn.startswith("*"):
        multiplier = int(btn.lstrip("*"))
        new = num * multiplier
    elif btn.startswith("/"):
        divisor = int(btn.lstrip("/"))
        new = num // divisor
    elif "->" in btn:
        new = int(str(num).replace(*btn.split("->")))
    elif btn == "oct":
        new = int(oct(num)[2:])
    elif btn == "bksp":
        if new := str(num)[:-1]:
            new = int(new)
        else:
            new = 0
    else:
        new = int(str(num) + btn) if num else int(btn)

    return new


results = set()

for sequence in itertools.product(buttons, repeat=3):
    number = 0

    for button in sequence:
        number = press_button(button, number)

    results.add(number)

print(sum(results))
