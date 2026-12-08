with open("input.txt") as f:
    barcodes = [line.strip() for line in f]

def valid_sequence(barcode, length):
    sequence = ["?"] * length
    for count, value in enumerate(barcode):
        if value == "?": continue

        pos = count % length

        if sequence[pos] not in ("?", value):
            return False

        sequence[pos] = value

    return True

total = 0

for barcode in barcodes:
    for i in range(1, len(barcode) + 1):
        if valid_sequence(barcode, i):
            total += i
            break

print(total)