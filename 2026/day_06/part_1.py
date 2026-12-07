from collections import defaultdict, deque
import math


with open("input.txt") as file:
    data = [line.strip().split("-") for line in file if line.strip() != ""]

edges = defaultdict(lambda: set())

for s, e in data:
    s, e = int(s), set(map(int, e.split(",")))
    edges[s] = edges[s].union(e)
    for p in e:
        edges[p].add(s)

grid_size = math.sqrt(len(edges))


def find_position(s: int):
    seen = set([s])
    pq = deque([(s, 0)])
    
    while pq:
        cur, i = pq.popleft()
        sides = edges[cur]
        if len(sides) < 4:
            return cur, i
        
        for e in sides:
            if e not in seen:
                seen.add(e)
                pq.append((e, i+1))


for start in (i for i, y in edges.items() if len(y) == 4):
    end, min_length = find_position(start)
    if min_length == grid_size // 2:
        print(start)
        break
    

