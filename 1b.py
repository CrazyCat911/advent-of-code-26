from functools import reduce

with open("1.txt", "r") as f:
    raw_input = f.read()

input_formatted = [int(v) for v in raw_input.splitlines()]

id_frequencies: dict[int, int] = {}

for id in input_formatted:
    id_frequencies[id] = id_frequencies.get(id, 0) + 1

id_frequencies_sorted = sorted(
    id_frequencies.items(), key=lambda item: item[1], reverse=False
)

top_three = []

for i in range(3):
    top_three.append(id_frequencies_sorted[i][0])

print(reduce(lambda a, b: a * b, top_three))
