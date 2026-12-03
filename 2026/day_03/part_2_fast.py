with open("input.txt") as file:
    grid = [line.strip() for line in file if line.strip() != ""]

all_trees = set((y, x) for y, row in enumerate(grid) for x, val in enumerate(row) if val == "#")


def get_top_right(top_left: tuple[int, int]):
    y, x = top_left
    possible = set((i, j) for i, j in all_trees if i >= y and j > x)
    return possible
    

count = 0
for (y1, x1) in all_trees:
    for y2, x2 in get_top_right((y1, x1)):
        rot = y2 - y1
        size = x2 - x1 + rot
        
        other_corners = ((y1+size - rot, x1 - rot), (y1+size, x1+size - rot*2))
        
        if not all(0 <= i < len(grid) and 0 <= j < len(grid[0]) for i, j in other_corners):
            continue
        
        if all(grid[i][j] == "#" for i, j in other_corners):
            count += 1
    
print(count)