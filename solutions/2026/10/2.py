# https://adventofcode.com/2026/day/10

import heapq
import math
from enum import StrEnum
from pathlib import Path

import networkx as nx
from pydantic import BaseModel

input_file = Path(__file__).parent / "input.txt"


class Entity(StrEnum):
    PATH = "."
    CRYSTAL = "#"
    ROBOT = "@"
    SHELTER = "S"


class ScoredNode(BaseModel):
    score: float
    node: tuple[tuple[int, int], ...]
    instructions: int

    def __eq__(self, value: object, /) -> bool:
        return self.score == value.score

    def __gt__(self, other):
        return self.score > other.score

    def __lt__(self, other):
        return self.score < other.score

    def __ge__(self, other):
        return self.score >= other.score

    def __le__(self, other):
        return self.score <= other.score


def get_adjacent_nodes(n: tuple[int, int]) -> dict[str, tuple[int, int]]:
    return {
        "up": (n[0], n[1] - 1),
        "down": (n[0], n[1] + 1),
        "left": (n[0] - 1, n[1]),
        "right": (n[0] + 1, n[1]),
    }


regions = input_file.read_text().split("\n\n")
instruction_counts = []


def get_instruction_count(r: str):
    base_graph = nx.Graph()

    robots = []
    shelters = []

    for y, row in enumerate(r.split()):
        for x, entity in enumerate(row):
            node = (x, y)

            base_graph.add_node(node, entity=entity)

            if entity == Entity.ROBOT:
                robots.append(node)

            if entity == Entity.SHELTER:
                shelters.append(node)

            if entity != Entity.CRYSTAL:
                for neighbor in get_adjacent_nodes(node).values():
                    if (
                        neighbor in base_graph.nodes
                        and base_graph.nodes[neighbor]["entity"] != Entity.CRYSTAL
                    ):
                        base_graph.add_edge(node, neighbor)

    shelter_distances = {
        shelter: nx.single_source_shortest_path_length(base_graph, shelter)
        for shelter in shelters
    }

    true_graph = nx.Graph()
    true_graph.add_node(tuple(robots))

    unresolved = [ScoredNode(score=0, node=tuple(robots), instructions=0)]

    lowest_instruction_counts = {}

    while unresolved:
        scored_node = heapq.heappop(unresolved)
        triplet_node = scored_node.node

        if len(set(triplet_node).intersection(shelters)) == len(shelters):
            return scored_node.instructions

        neighbors = {
            k: [get_adjacent_nodes(base_node)[k] for base_node in triplet_node]
            for k in ["up", "down", "left", "right"]
        }

        for direction in ["up", "down", "left", "right"]:
            resolved = []

            for base_node, base_neighbor in zip(triplet_node, neighbors[direction]):
                if (
                    base_neighbor not in base_graph.nodes
                    or base_graph.nodes[base_neighbor]["entity"] == Entity.CRYSTAL
                ):
                    resolved.append(base_node)
                else:
                    resolved.append(base_neighbor)

            if (
                tuple(resolved) not in lowest_instruction_counts
                or scored_node.instructions + 1
                < lowest_instruction_counts[tuple(resolved)]
            ):
                score = max(
                    min(
                        shelter_distances[shelter].get(robot, math.inf)
                        for robot in resolved
                    )
                    for shelter in shelters
                )

                lowest_instruction_counts[tuple(resolved)] = (
                    scored_node.instructions + 1
                )

                heapq.heappush(
                    unresolved,
                    ScoredNode(
                        score=score + scored_node.instructions + 1,
                        node=tuple(resolved),
                        instructions=scored_node.instructions + 1,
                    ),
                )


print(math.prod([get_instruction_count(region) for region in regions]))
