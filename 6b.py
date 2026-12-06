from collections import namedtuple
from collections.abc import Hashable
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


def rotate_grid(grid: dict[Point, int], grid_size: int) -> dict[Point, int]:
    new_grid: dict[Point, int] = {}
    for (x, y), v in grid.items():
        new_grid[Point(grid_size - 1 - y, x)] = v
    return new_grid


def flip_grid(grid: dict[Point, int], grid_size: int) -> dict[Point, int]:
    new_grid: dict[Point, int] = {}
    for (x, y), v in grid.items():
        new_grid[Point(x, grid_size - 1 - y)] = v
    return new_grid


def transalte_grid(grid: dict[Point, int], delta: tuple[int, int]) -> dict[Point, int]:
    dx, dy = delta
    new_grid: dict[Point, int] = {}
    for (x, y), v in grid.items():
        new_grid[Point(x + dx, y + dy)] = v
    return new_grid


def all_transforms(grid: dict[Point, int], grid_size: int) -> list[dict[Point, int]]:
    result = []
    current = grid

    for _ in range(4):
        result.append(current)
        result.append(flip_grid(current, grid_size))
        current = rotate_grid(current, grid_size)

    return result


def reverse_dict[K, V: Hashable](dict_in: dict[K, V]) -> dict[V, K]:
    return {v: k for k, v in dict_in.items()}


# The light with ID 1 goes at coordinates 47,30.
# The light with ID 2 goes at coordinates 29,59.
# The light with ID 3 goes at coordinates 56,35.
goals = {1: Point(47, 30), 2: Point(29, 59), 3: Point(56, 35)}
for transformed_grid in all_transforms(grid, grid_size):
    id_to_point = reverse_dict(transformed_grid)
    dx = goals[1].x - id_to_point[1].x
    dy = goals[1].y - id_to_point[1].y
    translated_grid = reverse_dict(transalte_grid(transformed_grid, (dx, dy)))
    if goals.items() <= translated_grid.items():
        final_grid = translated_grid
        break

print(final_grid[2026])
