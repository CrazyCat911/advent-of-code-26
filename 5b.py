import networkx as nx
import matplotlib.pyplot as plt
from typing import Callable

type Operation = Callable[[int], int]


def op_append(a: int) -> Operation:
    return lambda num: int(str(num) + str(a))


def op_mult(a: int) -> Operation:
    return lambda num: num * a


def op_div(a: int) -> Operation:
    return lambda num: num // a


def op_replace(a: int, b: int) -> Operation:
    return lambda num: int(str(num).replace(str(a), str(b)))


def op_oct() -> Operation:
    return lambda num: int(oct(num)[2:])


def op_bksp() -> Operation:
    return lambda num: int(new) if (new := str(num)[:-1]) else 0


def parse_input(raw_input: str) -> list[Operation]:
    buttons: list[Operation] = []
    for button in raw_input.split(' '):
        instruction = button[1:-1]
        if instruction == 'bksp':
            to_add = op_bksp()
        elif instruction == 'oct':
            to_add = op_oct()
        elif instruction[0] == '*':
            a = int(instruction[1:])
            to_add = op_mult(a)
        elif instruction[0] == '/':
            a = int(instruction[1:])
            to_add = op_div(a)
        elif '->' in instruction:
            a, b = (int(n) for n in instruction.split('->', 1))
            to_add = op_replace(a, b)
        else:
            a = int(instruction)
            to_add = op_append(a)

        buttons.append(to_add)

    return buttons


with open('5.txt', 'r') as f:
    raw_input = f.read()

buttons = parse_input(raw_input)

possible_numbers_graph = nx.DiGraph()
possible_numbers_graph.add_node(0, explored=False)
while True:
    nodes = list(possible_numbers_graph.nodes(data='explored', default=False))
    unexplored = [(number, explored)
                  for number, explored in nodes if not explored]

    if not unexplored:
        break

    for old_number, _ in nodes:
        possible_numbers_graph.nodes[old_number]["explored"] = True
        for button in buttons:
            new_number = n if 0 <= (n := button(
                old_number)) <= 9999 else old_number
            if new_number not in possible_numbers_graph:
                possible_numbers_graph.add_node(new_number, explored=False)

            possible_numbers_graph.add_edge(old_number, new_number)

nodes = list(possible_numbers_graph.nodes())

print(sum(nodes))
