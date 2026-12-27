from collections import defaultdict, deque
import math

with open("input.txt") as f:
    input = [line.strip().split("-") for line in f]
input = [[int(line[0]), list(map(int, line[1].split(",")))] for line in input]

conns = defaultdict(list)

for conn in input:
    for num in conn[1]:
        conns[conn[0]].append(int(num))
        conns[num].append(conn[0])

# corners are lights with exactly 2 conns
corners = set()
for conn in conns:
    if len(conns[conn]) == 2:
        corners.add(conn)

LENGTH = int(math.sqrt(len(conns)) - 1)

def bfs(start, end):
    visited = set()
    queue = deque([(start, 0)])
    visited.add(start)

    while queue:
        node, dist = queue.popleft()

        if node == end: return dist

        for light in conns[node]:
            if light not in visited:
                queue.append((light, dist + 1))
                visited.add(light)

corners = list(corners)
adj = [corners[0]]
for corner in corners[1:]:
    if bfs(corners[0], corner) == LENGTH:
        adj.append(corner)
        break

print(adj)

da1 = bfs(adj[0], 1)
da2 = bfs(adj[0], 2)
da3 = bfs(adj[0], 3)
da2026 = bfs(adj[0], 2026)

db1 = bfs(adj[1], 1)
db2 = bfs(adj[1], 2)
db3 = bfs(adj[1], 3)
db2026 = bfs(adj[1], 2026)

def relative_coords(da, db):
    x = (da - db + LENGTH) // 2
    y = (da + db - LENGTH) // 2
    return x, y

rel1 = relative_coords(da1, db1)
rel2 = relative_coords(da2, db2)
rel3 = relative_coords(da3, db3)
rel2026 = relative_coords(da2026, db2026)

print(rel1, rel2, rel3, rel2026)

abs1 = (47, 30)
abs2 = (29, 59)

print(f"1->2 relative: {(rel2[0] - rel1[0], rel2[1] - rel1[1])}")
print(f"1->2 absolute: {(abs2[0] - abs1[0], abs2[1] - abs1[1])}")

# so reflection in x = 0 i.e. (x, y) -> (-x, y)
# translation required to get from (-13, 4) to (47, 30):
translation = abs1[0] - (-rel1[0]), abs1[1] - rel1[1]
print(f"translation: {translation}") 

final = (-rel2026[0] + translation[0], rel2026[1] + translation[1])
print(f"{final[0]},{final[1]}")







