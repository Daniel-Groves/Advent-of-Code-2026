from math import isqrt

with open("input.txt") as f:
    lines = [line.strip() for line in f]

lines = [line[line.index(":") + 2:] for line in lines]
seed, start, length = lines[0], int(lines[1]) , int(lines[2])

start += 100000000000000

def get_group_no_and_starter(target):
    # take target to group using formula worked out using inequalities and summation
    g = (1 + isqrt(1 + 8*(target-len(seed))))//2
    starter = len(seed) + (g-1)*(g)//2

    return g, starter

def og_pos(group_no, group_starter, target):
    return (group_no - 1) * 2 - (target - group_starter)

password = ""

for i in range(start - 1, start + length - 1):
    simplified = i
    while simplified >= len(seed):
        simplified = og_pos(*get_group_no_and_starter(simplified), simplified)

    password += seed[simplified]

print(password)