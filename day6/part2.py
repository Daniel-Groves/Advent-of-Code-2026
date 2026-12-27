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


# edges along one side of square grid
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

# find adjacent corners as points A and B
# adjacent corners are LENGTH edges apart
corners = list(corners)
adj = [corners[0]]
for corner in corners[1:]:
    if bfs(corners[0], corner) == LENGTH:
        adj.append(corner)
        break

print(adj)

# distance from one corner to points of interest
da1 = bfs(adj[0], 1)
da2 = bfs(adj[0], 2)
da3 = bfs(adj[0], 3)
da2026 = bfs(adj[0], 2026)


# distance from adjacent corner to points of interest
db1 = bfs(adj[1], 1)
db2 = bfs(adj[1], 2)
db3 = bfs(adj[1], 3)
db2026 = bfs(adj[1], 2026)

# give A and B arbitrary relative coordinates
# A = (0, 0), B = (LENGTH, 0)

# da = x + y
# db = (LENGTH - x) + y

# combining and re-arranging gives us following formula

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
abs3 = (56, 35)

# compare displacement between lights 1 and 2
# to find orientation of grid regardless of position
rel_d12 = (rel2[0] - rel1[0], rel2[1] - rel1[1])
abs_d12 = (abs2[0] - abs1[0], abs2[1] - abs1[1])

print(f"1->2 relative: {rel_d12}")
print(f"1->2 absolute: {abs_d12}")

def orientations(x, y):
    return [(x, y), (-x, y), (x, -y), (-x, -y), (y, x), (-y, x), (y, -x), (-y, -x)]

ori_idxs = []
for idx, ori in enumerate(orientations(*rel_d12)):
    if ori == abs_d12:
        ori_idxs.append(idx)

rel_d13 = (rel3[0] - rel1[0], rel3[1] - rel1[1])
abs_d13 = (abs3[0] - abs1[0], abs3[1] - abs1[1])

ori_idxs = [ori for ori in ori_idxs if orientations(*rel_d13)[ori] == abs_d13]
assert len(ori_idxs) == 1
ori_idx = ori_idxs[0]

oriented1 = orientations(*rel1)[ori_idx]

# find translation needed to align oriented light 1 with known abs coords
translation = abs1[0] - oriented1[0], abs1[1] - oriented1[1]
print(f"translation: {translation}") 

# apply same orientation and translation to 2026
oriented2026 = orientations(*rel2026)[ori_idx]
final = (oriented2026[0] + translation[0], oriented2026[1] + translation[1])
print(f"{final[0]},{final[1]}")
