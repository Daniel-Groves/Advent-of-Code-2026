with open("input.txt") as f:
    input = [line.strip() for line in f]

instrs = {}
for line in input:
    key = line[:line.index(" ")]
    op = line[line.index("is") + 3]
    if op == "a":
        # at instr
        x, y = (line[line.index(op) + 3:]).split(",")
        instrs[key] = ["at", (int(x), int(y))]
    elif op == "b":
        # between instr
        loc1, loc2 = (line[line.index(op) + 8:]).split(" and ")
        instrs[key] = ["between", loc1, loc2]
    else:
        # from instr
        x, y = (line[line.index(op):line.index("from")]).split(",")
        loc = line[line.index("from") + 5:]
        instrs[key] = ["from", (int(x), int(y)), loc]

print(instrs)

def add_coords(c1, c2):
    return (c1[0] + c2[0], c1[1] + c2[1])

def avg_coords(c1, c2):
    return ((c1[0] + c2[0])//2, (c1[1] + c2[1])//2)

def find_location(target):

    instr = instrs[target]
    # base case
    if instr[0] == "at":
        return instr[1]

    if instr[0] == "from":
        return add_coords(instr[1], find_location(instr[2]))

    if instr[0] == "between":
        return avg_coords(find_location(instr[1]), find_location(instr[2]))

print(find_location("QJWK"))