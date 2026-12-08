with open("input.txt") as f:
    barcode = "".join(line.strip() for line in f)

def valid_sequence(known, length):
    sequence = {}
    for idx, value in known:
        pos = idx % length

        if pos in sequence and sequence[pos] != value:
            return False

        sequence[pos] = value

    return True

total = 0

known = [(i, v) for i, v in enumerate(barcode) if v != "?"]

for i in range(1, len(barcode) + 1):
    if valid_sequence(known, i):
        total += i
        break

print(total)