from collections import deque
from heapq import heappop, heappush


with open("input.txt") as file:
    grids = [[i.strip() for i in g.split()] for g in file.read().strip().split("\n\n")]


def dist_from_shelter(grid, shelters):
    dist = {s: 0 for s in shelters}
    pq = deque([(0, s) for s in shelters])
    while pq:
        steps, (y, x) = pq.popleft()
        nbs = ((y-1, x), (y+1, x), (y, x-1), (y, x+1)) # top, bottom, left, right
        for ny, nx in nbs:
            if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]) and \
                grid[ny][nx] != "#" and (ny, nx) not in dist.keys():
                pq.append((steps+1, (ny, nx)))
                dist[(ny, nx)] = steps+1
    return dist


def find_closest_shelter(grid, robots, dist):
    start = tuple((r) for r in robots)
    seen = {start}
    pq = [(max(dist[r] for r in start), 0, start)]
    while pq:
        _, steps, robots = heappop(pq)
        if sum(grid[ry][rx] == "S" for ry, rx in robots) == len(robots):
            return steps
        nbs = ((-1, 0), (1, 0), (0, -1), (0, 1)) # top, bottom, left, right
        for dy, dx in nbs:
            n_robots = []
            for ry, rx in robots:
                ny, nx = ry + dy, rx + dx
                if grid[ny][nx] == "#":
                    n_robots.append((ry, rx))
                else:
                    n_robots.append((ny, nx))
            n_robots = tuple(n_robots)
            if n_robots in seen:
                continue
            h = max(dist[r] for r in n_robots)
            heappush(pq, (steps + 1 + h, steps + 1, n_robots))
            seen.add(n_robots)


total = 1
for grid in grids:
    robots = []
    shelters = []
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == "S":
                shelters.append((y, x))
            elif grid[y][x] == "@":
                robots.append((y, x))

    dist = dist_from_shelter(grid, shelters)
    total *= find_closest_shelter(grid, robots, dist)

print(total)
