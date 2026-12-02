from collections import Counter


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


c = {col: 0 for col in order}
c.update(dict(Counter(data).items()))

current = "r"
total = 0

for _ in data:
    dists = sorted(distances[current].items(), key=lambda x: x[1], reverse=True)
    for col, dist in dists:
        if c[col] > 0:
            total += dist
            c[col] -= 1
            current = col
            break
    
print(total)
