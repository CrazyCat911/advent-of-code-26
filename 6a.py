from collections import namedtuple
from math import sqrt
import networkx as nx

Point = namedtuple("Point", ("x", "y"))


with open("6.txt", "r") as f:
    raw_input = f.read()

light_graph = nx.Graph()

for line in raw_input.splitlines():
    raw_id, raw_connections = line.split("-")
    final_id = int(raw_id)
    final_connections = {int(v) for v in raw_connections.split(",")}
    edges_to_add = {(final_id, connection) for connection in final_connections}
    light_graph.add_edges_from(edges_to_add)

grid: dict[Point, int] = {}

grid_size = int(sqrt(light_graph.number_of_nodes()))
center_index = (grid_size + 1) // 2 - 1
middle_point = Point(center_index, center_index)
corners = [i for i, deg in light_graph.degree() if deg == 2]
edge_points = [i for i, deg in light_graph.degree() if deg == 3]
top_row_possible = corners + edge_points
starting_corner = next(iter(corners))
neighbours_of_starting_corner = tuple(light_graph.neighbors(starting_corner))


grid[Point(0, 0)] = starting_corner

# Fill top row
x = 1
previous_point = grid[Point(0, 0)]
while True:
    possible_next_points = set(light_graph.neighbors(previous_point)) & set(
        top_row_possible
    ) - set(grid.values())
    next_point = next(iter(possible_next_points))
    grid[Point(x, 0)] = next_point

    if next_point in corners:
        break

    x += 1
    previous_point = next_point

for y in range(1, grid_size):
    for x in range(grid_size):
        cell_above = grid[Point(x, y - 1)]
        possible_next_points = {
            v for v in light_graph.neighbors(cell_above) if v not in grid.values()
        }
        next_point = next(iter(possible_next_points))
        grid[Point(x, y)] = next_point


print(grid[middle_point])
