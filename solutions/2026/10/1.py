# https://adventofcode.com/2026/day/10

import itertools
import math
from enum import StrEnum
from pathlib import Path

import networkx as nx

input_file = Path(__file__).parent / "input.txt"


class Entity(StrEnum):
    PATH = "."
    CRYSTAL = "#"
    ROBOT = "@"
    SHELTER = "S"


regions = input_file.read_text().split("\n\n")
instruction_counts = []

for region in regions:
    graph = nx.Graph()

    robots = []
    shelters = []

    for y, row in enumerate(region.split()):
        for x, entity in enumerate(row):
            node = (x, y)

            graph.add_node(node, entity=Entity(entity))

            if entity == Entity.ROBOT:
                robots.append(node)

            if entity == Entity.SHELTER:
                shelters.append(node)

            if entity != Entity.CRYSTAL:
                for neighbor in [(x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)]:
                    if (
                        neighbor in graph.nodes
                        and graph.nodes[neighbor]["entity"] != Entity.CRYSTAL
                    ):
                        graph.add_edge(node, neighbor)

    lengths = nx.multi_source_dijkstra_path_length(graph, robots)

    instruction_counts.append(sum([lengths[shelter] for shelter in shelters]))

print(math.prod(instruction_counts))
