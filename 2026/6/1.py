# https://adventofcode.com/2026/day/6

from pathlib import Path

import networkx as nx

input_file = Path(__file__).parent / "input.txt"

graph = nx.Graph()

for line in input_file.read_text().splitlines():
    origin, destinations = line.split("-")
    destinations = destinations.split(",")

    for d in destinations:
        graph.add_edge(origin, d)

corners = [node for node, degree in graph.degree if degree == 2]

for node in graph:
    corner_distances = {
        nx.shortest_path_length(graph, node, corner) for corner in corners
    }

    if len(corner_distances) == 1:
        print(node)
        break
