# https://adventofcode.com/2026/day/6

import typing as t
from pathlib import Path

import networkx as nx

input_file = Path(__file__).parent / "input.txt"


def is_center(node: t.Any, g: nx.Graph) -> bool:
    corners = [n for n, deg in g.degree if deg == 2]
    distances = {nx.shortest_path_length(g, node, corner) for corner in corners}

    return len(distances) == 1


graph = nx.Graph()

for line in input_file.read_text().splitlines():
    origin, destinations = line.split("-")
    destinations = destinations.split(",")

    for d in destinations:
        graph.add_edge(origin, d)

print(next((node for node in graph if is_center(node, graph))))
