def parse_input(raw_input: str) -> set[tuple[int, int]]:
    out = set()

    for y, line in enumerate(raw_input.splitlines()):
        for x, value in enumerate(line):
            if value == '#':
                out.add((x, y))

    return out


with open('3.txt', 'r') as f:
    raw_input = f.read()

grid = parse_input(raw_input)

max_x = max(x for x, _ in grid)

total_squares = 0

for (x1, y1) in grid:
    for x2 in range(x1 + 1, max_x + 1):
        y2 = y1 + (x2 - x1)
        if all(map(lambda point: point in grid, {(x1, y2), (x2, y2), (x2, y1)})):
            total_squares += 1

print(total_squares)
