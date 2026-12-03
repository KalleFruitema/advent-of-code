with open("input.txt") as file:
    grid = [line.strip() for line in file if line.strip() != ""]

seen_squares = set()

for y, row in enumerate(grid[:-1]):
    for x, val in enumerate(row[:-1]):
        if val == ".":
            continue
        
        # slow :C
        for size in range(1, (len(row) - x) + (len(grid) - y)): 
            for rot in range(0, size):                
                corners = ((y, x),                  (y + rot, x+size - rot),
                           (y+size - rot, x - rot), (y+size, x+size - rot*2))

                if not all(0 <= i < len(grid) and 0 <= j < len(row) for i, j in corners):
                    continue
                if all(grid[i][j] == "#" for i, j in corners):
                    seen_squares.add(corners)

print(len(seen_squares))