with open("input.txt") as f:
    input = [list(line.strip()) for line in f]

size = len(input[0])

def tl_squares(r, c, input):
    if input[r][c] != "#": return 0

    local_c = 0
    for i in range(1, size - max(r, c)):
        if [input[r + i][c], input[r][c + i], input[r + i][c + i]] == ["#","#","#"]:
            local_c += 1

    return local_c



count = 0

for r, row in enumerate(input):
    for c, cell in enumerate(row):
        count += tl_squares(r, c, input)

print(count)