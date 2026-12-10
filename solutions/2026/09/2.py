# https://adventofcode.com/2026/day/9

import copy
import itertools
from enum import Enum, StrEnum
from pathlib import Path

import networkx as nx
import rich
from rich.progress import track
from rich.status import Status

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
    ABOVE = {Trace.VERTICAL, Trace.ABOVE_AND_RIGHT, Trace.ABOVE_AND_LEFT}
    BELOW = {Trace.VERTICAL, Trace.BELOW_AND_RIGHT, Trace.BELOW_AND_LEFT}
    LEFT = {Trace.HORIZONTAL, Trace.ABOVE_AND_LEFT, Trace.BELOW_AND_LEFT}
    RIGHT = {Trace.HORIZONTAL, Trace.ABOVE_AND_RIGHT, Trace.BELOW_AND_RIGHT}


class Adjacency(Enum):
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


def get_adjacent_nodes(n: tuple[int, int]) -> dict[str, tuple[int, int]]:
    return {
        "above": (n[0], n[1] - 1),
        "below": (n[0], n[1] + 1),
        "left": (n[0] - 1, n[1]),
        "right": (n[0] + 1, n[1]),
    }


def can_connect(a: tuple[int, int], b: tuple[int, int], g: nx.Graph) -> bool:
    if not (g.has_node(a) and g.has_node(b)):
        return False

    if any(g.nodes[n]["trace"] == Trace.OBSTRUCTION for n in [a, b]) or graph.has_edge(
        a, b
    ):
        return False

    graph_copy = copy.deepcopy(g)
    graph_copy.add_edge(a, b)

    if graph_copy.degree[a] < 3 and graph_copy.degree[b] < 3:
        try:
            nx.find_cycle(graph_copy)
        except nx.NetworkXNoCycle:
            return True
        else:
            return all(
                graph_copy.degree[n] == 2
                for n in graph.nodes
                if graph.nodes[n]["trace"] != Trace.OBSTRUCTION
            )


graph = nx.Graph()

for y_index, row in enumerate(input_file.read_text().splitlines()):
    for x_index, current_trace in enumerate(row):
        node = (x_index, y_index)
        graph.add_node(node, trace=Trace(current_trace))

graph_state = copy.deepcopy(graph)


with Status("Building initial graph...") as status:
    while True:
        for node in graph:
            current_trace = graph.nodes[node]["trace"]
            if current_trace != Trace.DAMAGED:
                if current_trace != Trace.OBSTRUCTION:
                    match current_trace:
                        case _:
                            ...
                continue

            adjacent_nodes = get_adjacent_nodes(node)
            possible_connections = []

            for connecting_node, adjacency in zip(
                [
                    adjacent_nodes["above"],
                    adjacent_nodes["below"],
                    adjacent_nodes["left"],
                    adjacent_nodes["right"],
                ],
                [Adjacency.ABOVE, Adjacency.BELOW, Adjacency.LEFT, Adjacency.RIGHT],
            ):
                if connecting_node_data := graph.nodes.get(connecting_node):
                    if connecting_node_data["trace"] in adjacency.value:
                        possible_connections.append(
                            {
                                "adjacency": adjacency,
                                "damaged": connecting_node_data["trace"]
                                == Trace.DAMAGED,
                            }
                        )

            new_trace = None

            if len(possible_connections) == 2:
                new_trace = (
                    possible_connections[0]["adjacency"]
                    + possible_connections[1]["adjacency"]
                )
            else:
                undamaged = [
                    c["adjacency"] for c in possible_connections if not c["damaged"]
                ]

                for pair in itertools.combinations(Adjacency, 2):
                    if all(i in undamaged for i in pair):
                        new_trace = pair[0] + pair[1]

            if new_trace:
                graph.nodes[node]["trace"] = new_trace

        if nx.utils.graphs_equal(graph, graph_state):
            for node in graph:
                current_trace = graph.nodes[node]["trace"]
                adjacent_nodes = get_adjacent_nodes(node)
                destination = None

                if current_trace in Direction.ABOVE.value:
                    graph.add_edge(node, adjacent_nodes["above"])

                if current_trace in Direction.BELOW.value:
                    graph.add_edge(node, adjacent_nodes["below"])

                if current_trace in Direction.LEFT.value:
                    graph.add_edge(node, adjacent_nodes["left"])

                if current_trace in Direction.RIGHT.value:
                    graph.add_edge(node, adjacent_nodes["right"])

            break

        graph_state = copy.deepcopy(graph)

rich.print("[green]✓[/] Initial graph built")

cycle_attempts = 1

while True:
    for n1 in track(
        graph.nodes, description=f"Attempting to create cycle (#{cycle_attempts})..."
    ):
        full_cycle_connections = {}

        for n2 in get_adjacent_nodes(n1).values():
            if can_connect(n1, n2, graph):
                full_cycle_connections.setdefault(n1, []).append(n2)

        for node, connections in full_cycle_connections.copy().items():
            if len(connections) == 1:
                graph.add_edge(node, connections[0])
                full_cycle_connections.pop(node)

    try:
        nx.find_cycle(graph)
    except nx.NetworkXNoCycle:
        cycle_attempts += 1
        continue
    else:
        break

print_time = 0

for node in track(graph.nodes, description="Calculating microseconds..."):
    adjacent_nodes = get_adjacent_nodes(node)

    adjacencies = {k: graph.has_edge(node, v) for k, v in adjacent_nodes.items()}

    if adjacencies["above"] and adjacencies["below"]:
        trace = Trace.VERTICAL
    elif adjacencies["left"] and adjacencies["right"]:
        trace = Trace.HORIZONTAL
    elif adjacencies["above"] and adjacencies["left"]:
        trace = Trace.ABOVE_AND_LEFT
    elif adjacencies["above"] and adjacencies["right"]:
        trace = Trace.ABOVE_AND_RIGHT
    elif adjacencies["below"] and adjacencies["left"]:
        trace = Trace.BELOW_AND_LEFT
    elif adjacencies["below"] and adjacencies["right"]:
        trace = Trace.BELOW_AND_RIGHT
    else:
        trace = Trace.OBSTRUCTION

    print_time += trace.print_time * (1 + (node[0] * 1000) + node[1])

print(print_time)
