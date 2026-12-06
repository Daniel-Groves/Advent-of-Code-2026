with open("input.txt") as f:
    input = [list(line.strip()) for line in f]

size = len(input[0])

def tl_squares(r, c, input):
    if input[r][c] != "#": return 0

    local_c = 0
    for a in range(0, min(size - c - 1, size - r)):
        for b in range(1, min(r + 1, size - c - a)):
            if input[r + a][c + b] == input[r - b][c + a] == input[r + a - b][c + b + a] == "#":
                local_c += 1

    return local_c



count = 0

for r, row in enumerate(input):
    for c, cell in enumerate(row):
        count += tl_squares(r, c, input)

print(count)