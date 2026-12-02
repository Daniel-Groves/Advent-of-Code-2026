with open("input.txt") as f:
    input = f.readlines()[0]

def sorter(colour):
    return "oygbvr".index(colour)

arranged = sorted(list(input), key=sorter, reverse=True)

pattern = "roygbv"
curr_col = "r"
count = 0

for instr in arranged:
    count += (pattern.index(instr) - pattern.index(curr_col)) % 6
    if instr == curr_col: count += 6

    curr_col = instr
    
print(count)