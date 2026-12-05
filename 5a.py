import itertools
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

possible_numbers: set[int] = set()
for button_presses in range(4):
    for button_set in itertools.product(buttons, repeat=button_presses):
        num = 0
        for operation in button_set:
            num = operation(num)
        possible_numbers.add(num)

print(sum(possible_numbers))
