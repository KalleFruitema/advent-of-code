from collections import defaultdict, deque
import math
import random


with open("input.txt") as file:
    data = [line.strip().split("-") for line in file if line.strip() != ""]

edges = defaultdict(lambda: set())

for s, e in data:
    s, e = int(s), set(map(int, e.split(",")))
    edges[s] = edges[s].union(e)
    for p in e:
        edges[p].add(s)

grid_size: int = int(math.sqrt(len(edges)))


def find_target(s: int, target: int):
    seen = set([s])
    pq = deque([(s, 0)])
    
    while pq:
        cur, i = pq.popleft()
        sides = edges[cur]
        if cur == target:
            return i
        
        for e in sides:
            if e not in seen:
                seen.add(e)
                pq.append((e, i+1))


pins = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}

# find all points with certain distance to pin, for A B and C, then take the intersect of these.

real_dist_to_pin = {}
for start in (i for i in edges.keys() if i in pins.keys()):
    mh_dist = find_target(start, 2026)
    real_dist_to_pin[start] = mh_dist


def find_coords_at_dist(s: tuple[int, int], dist: int) -> set[tuple[int, int]]:
    x, y = s
    possible = set()
    for i in range(dist):
        j = dist - i
        possible.add((x + i, y + j))
        possible.add((x + j, y - i))
        possible.add((x - i, y - j))
        possible.add((x - j, y + i))

    assert len(possible) == dist*4
    return possible


def manhattan(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


# need a 4th point, take one randomely

coord_sets = []
for k, v in pins.items():
    possible = find_coords_at_dist(v, real_dist_to_pin[k])
    coord_sets.append(possible)

x_loc = set.intersection(*coord_sets)

while len(x_loc) > 1:
    new_point = random.choice(list(edges.keys()))
    if new_point in pins or new_point == 2026:
        continue
    
    n_coord_sets = []
    for k, v in pins.items():
        dist = find_target(k, new_point)
        n_coord_sets.append(find_coords_at_dist(v, dist))
        
    new_point_loc = set.intersection(*n_coord_sets)
    
    if len(new_point_loc) != 1:
        continue
    
    new_pos = new_point_loc.pop()
    
    dist_new = find_target(new_point, 2026)
    x_loc = {p for p in x_loc if manhattan(p, new_pos) == dist_new}
    
print(",".join(map(str, x_loc.pop())))
