def parse_input(raw_input: str) -> set[tuple[int, int]]:
    out = set()

    for y, line in enumerate(raw_input.splitlines()):
        for x, value in enumerate(line):
            if value == '#':
                out.add((x, y))

    return out


def add_tuple(a: tuple[int, ...], b: tuple[int, ...]):
    return tuple(x + y for x, y in zip(a, b, strict=True))


def sub_tuple(a: tuple[int, ...], b: tuple[int, ...]):
    return tuple(x - y for x, y in zip(a, b, strict=True))


with open('3.txt', 'r') as f:
    raw_input = f.read()

grid = parse_input(raw_input)

squares = 0

for p1 in grid:
    for p2 in grid:
        if p1 == p2:
            continue

        (dx, dy) = sub_tuple(p2, p1)
        square = ((p1, p2, add_tuple(p1, (dx + dy, dy - dx)),
                  add_tuple(p1, (dy, -dx))))
        if all((point in grid) for point in square):
            squares += 1

squares //= 4

print(squares)
