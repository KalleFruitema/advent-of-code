from collections import deque


with open("input.txt") as file:
    grids = [[i.strip() for i in g.split()] for g in file.read().strip().split("\n\n")]


def find_closest_shelter(grid, robots):
    seen = {tuple((robot[0], robot[1]) for robot in robots)}
    pq = deque([(0, tuple((robot[0], robot[1]) for robot in robots))])
    while pq:
        steps, robots = pq.popleft()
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
            pq.append((steps+1, n_robots))
            seen.add(n_robots)


total = 1
for grid in grids:
    robots = []
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == "@":
                robots.append((y, x))
    
    gridsum = find_closest_shelter(grid, robots)
    total *= gridsum

print(total)