import re
import numpy as np

with open("input.txt") as f:
    input = [line.strip() for line in f]

locations = {}
equations = []

for line in input:
    for loc in re.findall(r"[A-Z]+", line):
        if not loc in locations:
            locations[loc] = len(locations)

xc_col = len(locations)
yc_col = xc_col + 1
col_count = yc_col + 1

for line in input:
    key, instr = line.split(" is ")
    key_col = locations[key]
    equation = [0] * col_count

    if instr.startswith("at"):
        # at instr
        x, y = map(int, instr[3:].split(","))
        equation[key_col], equation[xc_col], equation[yc_col] = 1, x, y
    elif instr.startswith("between"):
        # between instr
        loc1, loc2 = instr[8:].split(" and ")
        equation[key_col], equation[locations[loc1]], equation[locations[loc2]] = -2, 1, 1
    else:
        # from instr
        offset, loc = instr.split(" from ")
        x, y = map(int, offset.split(","))
        equation[key_col], equation[locations[loc]], equation[xc_col], equation[yc_col] = -1, 1, -x, -y

    equations.append(equation)

equations = np.array(equations)

A = equations[:,:-2]
b = equations[:,-2:]

results, *_ = np.linalg.lstsq(A, b)
x, y = map(round, results[locations["X"]])
print(f"{x},{y}")