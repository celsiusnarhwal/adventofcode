# https://adventofcode.com/2026/day/6

import itertools
from pathlib import Path

import networkx as nx
import sympy as sp

input_file = Path(__file__).parent / "input.txt"


graph = nx.Graph()

# Map all connections on a graph
for line in input_file.read_text().splitlines():
    origin, destinations = line.split("-")
    destinations = destinations.split(",")

    for dest in destinations:
        graph.add_edge(origin, dest)

# Determine the dimensions of the grid using the length of the shortest corner-to-corner path
corners = [node for node, degree in graph.degree if degree == 2]
side_length = (
    min(
        [
            nx.shortest_path_length(graph, *corner_pair)
            for corner_pair in itertools.combinations(corners, 2)
        ]
    )
    + 1
)

# Get the isomorphic mapping between the original graph and a 2D-grid graph with the same dimensions
mapping: dict = nx.vf2pp_isomorphism(graph, nx.grid_2d_graph(side_length, side_length))

# Map the three nodes whose desired end states are known
known_targets = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

# Solve the 2D affine transformation formula for the collective of known targets
a, b, c, d, e, f, x, y = sp.symbols("a b c d e f x y")

x_formula = (a * x) + (b * y) + c
y_formula = (d * x) + (e * y) + f

equations = []

for node, target in known_targets.items():
    old_x, old_y = mapping[node]
    new_x, new_y = target

    for formula, result in zip([x_formula, y_formula], [new_x, new_y]):
        equations.append(sp.Eq(formula.subs({x: old_x, y: old_y}), result))

affine_variables = sp.solve(equations)

# Substitute the solved variables into the formula to get the answer
light_id = "2026"
substitutions = {**affine_variables, x: mapping[light_id][0], "y": mapping[light_id][1]}

print((x_formula.subs(substitutions), y_formula.subs(substitutions)))
