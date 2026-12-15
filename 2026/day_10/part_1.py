from collections import deque


with open("input.txt") as file:
    grids = [[i.strip() for i in g.split()] for g in file.read().strip().split("\n\n")]


def find_closest_shelter(grid, robot):
    seen = set([(robot[0], robot[1])])
    pq = deque([(0, (robot[0], robot[1]))])
    while pq:
        steps, (y, x) = pq.popleft()
        if grid[y][x] == "S":
            return steps
        nbs = ((y-1, x), (y+1, x), (y, x-1), (y, x+1)) # top, bottom, left, right
        for ny, nx in nbs:
            if 0 <= ny < len(grid) and 0 <= nx < len(grid[0]) and \
                grid[ny][nx] != "#" and (ny, nx) not in seen:
                pq.append((steps+1, (ny, nx)))
                seen.add((ny, nx))


total = 1
for grid in grids:
    robots = []
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == "@":
                robots.append((y, x))
    
    gridsum = 0       
    for robot in robots:
        gridsum += find_closest_shelter(grid, robot)
    total *= gridsum

print(total)