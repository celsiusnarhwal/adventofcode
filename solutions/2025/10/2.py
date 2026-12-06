# https://adventofcode.com/2025/day/10

from pathlib import Path

from pydantic import BaseModel
from z3 import Int, Optimize, Sum, sat


class Schematic(BaseModel):
    buttons: list[tuple]
    joltages: list[int]


def find_minimum_presses(schm: Schematic):
    opt = Optimize()
    press_counts = [Int(f"button_{i}") for i in range(len(schm.buttons))]

    for p in press_counts:
        opt.add(p >= 0)

    for index, goal in enumerate(schm.joltages):
        relevant_buttons = [
            press_counts[button_index]
            for button_index, button_data in enumerate(schm.buttons)
            if index in button_data
        ]

        opt.add(Sum(relevant_buttons) == goal)

    opt.minimize(Sum(press_counts))

    if opt.check() == sat:
        model = opt.model()
        return sum(model[p].as_long() for p in press_counts)


input_file = Path(__file__).parent / "input.txt"
schematics = []

schematic_strs = [i.split() for i in input_file.read_text().splitlines()]


for schematic in schematic_strs:
    buttons = []

    for button_str in schematic[1:-1]:
        button = eval(button_str)

        if not isinstance(button, tuple):
            button = (button,)

        buttons.append(button)

    joltage_str = schematic[-1][1:-1].split(",")
    joltages = [int(i) for i in joltage_str]

    schematics.append(Schematic(buttons=buttons, joltages=joltages))


mininum_presses = [find_minimum_presses(schematic) for schematic in schematics]
print(sum(mininum_presses))
