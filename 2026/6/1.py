# https://adventofcode.com/2026/day/6

from pathlib import Path

import networkx as nx

input_file = Path(__file__).parent / "input.txt"

graph = nx.Graph()

# Map all connections on a graph
for line in input_file.read_text().splitlines():
    origin, destinations = line.split("-")
    destinations = destinations.split(",")

    for d in destinations:
        graph.add_edge(origin, d)

# The node in the center is the only one equidistant from all corners. First, find
# the corners by getting all nodes with only two connections
corners = [node for node, degree in graph.degree if degree == 2]

# Then iterate over all nodes and measure their distance from each corner
for node in graph:
    corner_distances = {
        nx.shortest_path_length(graph, node, corner) for corner in corners
    }

    if len(corner_distances) == 1:
        print(node)
        break
