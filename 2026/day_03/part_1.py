with open("input.txt") as file:
    grid = [line.strip() for line in file if line.strip() != ""]

seen_squares = set()

for y, row in enumerate(grid[:-1]):
    for x, val in enumerate(row[:-1]):
        if val == ".":
            continue
        
        for size in range(1, min(len(row) - x, len(grid) - y)):
            corners = ((y, x),      (y, x+size),
                       (y+size, x), (y+size, x+size))

            if all(grid[i][j] == "#" for i, j in corners):
                seen_squares.add(corners)

print(len(seen_squares))