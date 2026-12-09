# https://adventofcode.com/2026/day/9

import copy
import itertools
from enum import Enum, StrEnum
from pathlib import Path

import networkx as nx

input_file = Path(__file__).parent / "input.txt"


class Trace(StrEnum):
    OBSTRUCTION = "#"
    DAMAGED = "."
    VERTICAL = "|"
    HORIZONTAL = "-"
    BELOW_AND_RIGHT = "F"
    BELOW_AND_LEFT = "7"
    ABOVE_AND_RIGHT = "L"
    ABOVE_AND_LEFT = "J"

    @property
    def print_time(self) -> int:
        return {
            self.VERTICAL: 2,
            self.HORIZONTAL: 3,
            self.BELOW_AND_RIGHT: 5,
            self.BELOW_AND_LEFT: 7,
            self.ABOVE_AND_RIGHT: 11,
            self.ABOVE_AND_LEFT: 13,
        }.get(self, 0)


class Direction(Enum):
    ABOVE = {Trace.VERTICAL, Trace.BELOW_AND_LEFT, Trace.BELOW_AND_RIGHT, Trace.DAMAGED}
    BELOW = {Trace.VERTICAL, Trace.ABOVE_AND_LEFT, Trace.ABOVE_AND_RIGHT, Trace.DAMAGED}
    LEFT = {
        Trace.HORIZONTAL,
        Trace.ABOVE_AND_RIGHT,
        Trace.BELOW_AND_RIGHT,
        Trace.DAMAGED,
    }
    RIGHT = {
        Trace.HORIZONTAL,
        Trace.ABOVE_AND_LEFT,
        Trace.BELOW_AND_LEFT,
        Trace.DAMAGED,
    }

    def __add__(self, other):
        if not isinstance(other, type(self)):
            raise TypeError(
                f"unsupported operand type(s) for +: '{type(self)}' and '{type(other)}'"
            )

        if self == other:
            raise ValueError("operands for + cannot be equal")

        match [self, other]:
            case [self.ABOVE, self.BELOW]:
                return Trace.VERTICAL
            case [self.LEFT, self.RIGHT]:
                return Trace.HORIZONTAL
            case [self.BELOW, self.RIGHT]:
                return Trace.BELOW_AND_RIGHT
            case [self.BELOW, self.LEFT]:
                return Trace.BELOW_AND_LEFT
            case [self.ABOVE, self.RIGHT]:
                return Trace.ABOVE_AND_RIGHT
            case [self.ABOVE, self.LEFT]:
                return Trace.ABOVE_AND_LEFT

        return other.__add__(self)


graph = nx.DiGraph()

for y_index, row in enumerate(input_file.read_text().splitlines()):
    for x_index, trace in enumerate(row):
        node = (x_index, y_index)
        graph.add_node(node, trace=Trace(trace))

graph_state = copy.deepcopy(graph)

while True:
    for node in graph:
        if graph.nodes[node]["trace"] != Trace.DAMAGED:
            continue

        above = graph.nodes.get((node[0], node[1] - 1))
        below = graph.nodes.get((node[0], node[1] + 1))
        left = graph.nodes.get((node[0] - 1, node[1]))
        right = graph.nodes.get((node[0] + 1, node[1]))

        possible_connections = []

        for connecting_node, direction in zip(
            [above, below, left, right],
            [Direction.ABOVE, Direction.BELOW, Direction.LEFT, Direction.RIGHT],
        ):
            if connecting_node and connecting_node["trace"] in direction.value:
                possible_connections.append(
                    {
                        "direction": direction,
                        "damaged": connecting_node["trace"] == Trace.DAMAGED,
                    }
                )

        new_trace = None

        if len(possible_connections) == 2:
            new_trace = (
                possible_connections[0]["direction"]
                + possible_connections[1]["direction"]
            )
        else:
            undamaged = [
                c["direction"] for c in possible_connections if not c["damaged"]
            ]

            for pair in itertools.combinations(Direction, 2):
                if all(i in undamaged for i in pair):
                    new_trace = pair[0] + pair[1]

        if new_trace:
            graph.nodes[node]["trace"] = new_trace

    if nx.utils.graphs_equal(graph, graph_state):
        break

    graph_state = copy.deepcopy(graph)

print_time = 0

for node in graph:
    trace = graph.nodes[node]["trace"]
    print_time += trace.print_time * (1 + (node[0] * 1000) + node[1])

print(print_time)
