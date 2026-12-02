with open("input.txt") as file:
    data = "".join([line.strip() for line in file if line.strip() != ""])

order = "roygbv"

distances = {}

for i, col1 in enumerate(order):
    distances.update({col1: {}})
    for y, col2 in enumerate(order):
        s = order.index(col1)
        e = (order*2)[s+1:].index(col2) + 1
        distances[col1].update({col2: e})
# caching instead of precomputing also works

current = "r"
total = 0

for col in data:
    total += distances[current][col]
    current = col

print(total)