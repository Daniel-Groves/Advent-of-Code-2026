with open("input.txt") as f:
    input = f.readlines()[0]

arranged = sorted(list(input), key=lambda c: "oygbvr".index(c), reverse=True)

pattern = "roygbv"
curr_col = "r"
count = 0

for instr in arranged:
    count += (pattern.index(instr) - pattern.index(curr_col)) % 6
    if instr == curr_col: count += 6

    curr_col = instr

print(count)