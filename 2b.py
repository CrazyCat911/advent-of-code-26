with open('2.txt', 'r') as f:
    raw_input = f.read()

input_formatted: list[int] = []

for v in raw_input:
    match v:
        case "r":
            map_to = 0
        case "o":
            map_to = 1
        case "y":
            map_to = 2
        case "g":
            map_to = 3
        case "b":
            map_to = 4
        case "v":
            map_to = 5
        case _:
            raise ValueError("Character other than roygbv found")
    input_formatted.append(map_to)

input_sorted = sorted(
    input_formatted, key=lambda v: 6 if v == 0 else v, reverse=True)

total_distance = 0
current_location = 0

for instruction in input_sorted:
    if current_location == instruction:
        total_distance += 6
    else:
        total_distance += (instruction - current_location) % 6

    current_location = instruction

print(total_distance)
