# https://adventofcode.com/2026/day/4

from collections import deque
from pathlib import Path

import networkx as nx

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
        if res := str(num)[:-1]:
            new = int(res)
        else:
            new = 0
    else:
        new = int(str(num) + btn) if num else int(btn)

    return new if new <= 9999 else number


start = 0

graph = nx.DiGraph()
graph.add_node(start)
d = deque([start])

while d:
    number = d.popleft()

    for button in buttons:
        result = press_button(button, number)

        if result not in graph:
            d.append(result)

        graph.add_edge(number, result, input=button)

print(sum(nx.descendants(graph, start)))
