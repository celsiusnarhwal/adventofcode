# https://adventofcode.com/2025/day/10
from collections import deque
from pathlib import Path

from pydantic import BaseModel


class Schematic(BaseModel):
    lights: list[bool]
    buttons: list[tuple]


def find_minimum_presses(schm: Schematic):
    queue = deque()
    visited = set()

    queue.appendleft(([False] * len(schm.lights), 0))

    while True:
        goal = schm.lights
        initial_state, presses = queue.popleft()

        if initial_state == goal:
            return presses

        for btn in schm.buttons:
            state = initial_state.copy()

            for index in btn:
                state[index] = not state[index]

            if tuple(state) not in visited:
                visited.add(tuple(state))
                queue.append((state, presses + 1))


input_file = Path(__file__).parent / "input.txt"
schematics = []

schematic_strs = [i.split() for i in input_file.read_text().splitlines()]


for schematic in schematic_strs:
    lights = [light == "#" for light in list(schematic[0][1:-1])]
    buttons = []

    for button_str in schematic[1:-1]:
        button = eval(button_str)

        if not isinstance(button, tuple):
            button = (button,)

        buttons.append(button)

    schematics.append(Schematic(lights=lights, buttons=buttons))


mininum_presses = [find_minimum_presses(schematic) for schematic in schematics]
print(sum(mininum_presses))
