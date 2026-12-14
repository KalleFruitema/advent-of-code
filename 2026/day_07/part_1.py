import re


with open("input.txt") as file:
    data = [line.strip() for line in file if line.strip() != ""]

steady = []
i = 0
while i < len(data):
    if "is at" in data[i]:
        steady.append(data.pop(i))
    else:
        i += 1

coords = {}

for i in steady:
    node, x, y = re.findall(r"([A-Z]+).*?([0-9]+),([0-9]+)", i)[0]
    coords[node] = (int(x), int(y))
    
# map of which nodes require which nodes to be found, so i can go through them in this order.
# a: [[b, c]]
# d: [[e], [1, 2]]

mapped = {}

for line in data:
    if "from" in line:
        node, x_off, y_off, start = re.findall(r"([A-Z]+).*?([-\+0-9]+),([-\+0-9]+).*?([A-Z]+)", line)[0]
        mapped[node] = [[start], [int(x_off), int(y_off)]]
    elif "between" in line:
        node, b1, b2 = re.findall(r"([A-Z]+).*?([A-Z]+).*?([A-Z]+)", line)[0]
        mapped[node] = [[b1, b2]]


def find(node, val):
    for i in (i for i in val[0] if i not in coords.keys()):
        find(i, mapped[i])
        
    if len(val) == 2:
        start, (x_off, y_off) = val
        start = start[0]
        x, y = coords[start][0] + x_off, coords[start][1] + y_off
        coords[node] = (x, y)
    else:
        b1, b2 = val[0]
        diff_x, diff_y = abs(coords[b1][0] - coords[b2][0]), abs(coords[b1][1] - coords[b2][1])
        x = min(coords[b1][0], coords[b2][0]) + diff_x // 2 
        y = min(coords[b1][1], coords[b2][1]) + diff_y // 2
        coords[node] = (x, y)


target = "CGSJ"
find(target, mapped[target])

print(",".join(map(str, coords[target])))
