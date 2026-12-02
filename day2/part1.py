with open("input.txt") as f:
    input = list(f.readlines()[0])

pattern = "roygbv"
curr_col = "r"
count = 0

for instr in input:
    count += (pattern.index(instr) - pattern.index(curr_col)) % 6
    if instr == curr_col: count += 6

    curr_col = instr



print(count)