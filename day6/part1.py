from collections import defaultdict, deque
import math

with open("input.txt") as f:
    input = [line.strip().split("-") for line in f]
input = [[int(line[0]), list(map(int, line[1].split(",")))] for line in input]

conns = defaultdict(list)

nums = set()
for conn in input:
    for num in conn[1]:
        conns[conn[0]].append(int(num))
        conns[num].append(conn[0])

lights = conns.keys()

# corners are lights with exactly 2 conns
corners = set()
for conn in conns:
    if len(conns[conn]) == 2:
        corners.add(conn)

LENGTH = math.sqrt(len(conns)) - 1

def bfs(start, max_dist):
    visited = set()
    queue = deque([(start, 0)])
    visited.add(start)
    correct_dists = set()

    while queue:
        node, dist = queue.popleft()

        if dist == max_dist:
            correct_dists.add(node)
        if dist > max_dist: continue

        for light in conns[node]:
            if light not in visited:
                queue.append((light, dist + 1))
                visited.add(light)

    return correct_dists

cands = []

for corner in corners:
    cands.append(bfs(corner, LENGTH))

print(cands[0] & cands[1] & cands[2] & cands[3])



