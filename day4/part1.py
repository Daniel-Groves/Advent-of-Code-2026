with open("input.txt") as f:
    barcodes = [list(line.strip()) for line in f]

def valid_sequence(barcode, length):
    sequence = ["?"] * length
    for count, value in enumerate(barcode):
        seq_pos = count % length
        if value == "?" or sequence[seq_pos] == value:
            continue
        elif sequence[seq_pos] == "?":
            sequence[seq_pos] = value
        else:
            return False

    return "".join(sequence)

total = 0

for barcode in barcodes:
    for i in range(1, len(barcode) + 1):
        if valid_sequence(barcode, i):
            total += i
            break

print(total)