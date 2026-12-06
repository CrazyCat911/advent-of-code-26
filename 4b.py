def try_size(size: int, barcode: str) -> bool:
    colour_list: list[str | None] = [None] * size

    for i, colour in enumerate(barcode):
        index = i % size

        if colour == "?":
            continue
        if colour_list[index] == None:
            colour_list[index] = colour
        elif colour_list[index] != colour:
            return False

    return True


with open("4.txt", "r") as f:
    raw_input = f.read()

barcodes = ["".join(raw_input.splitlines())]

total_cost = 0

for barcode in barcodes:
    size = 0

    while True:
        size += 1

        if try_size(size, barcode):
            print(f"Cost: {size} | Barcode: {barcode}")
            total_cost += size
            break

print(total_cost)
