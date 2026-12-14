import re


with open("input.txt") as file:
    data = [line.strip() for line in file if line.strip() != ""]
    N = len(data)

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

shovel = None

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


def find_closest_known_offset(node, target="X", path=[]):
    """only works for offset lines, not for between"""
    path.append(node)
    if node != target and (node in mapped.keys() or node in coords.keys()):
        return path
    need = mapped[node][0][0]
    path.append(need)
    if (need in mapped.keys() or need in coords.keys()) and all(mapped[need][0]):
        return path
    for k, v in mapped.items():
        if need in v[0]:
            path.append(k)
            return path
    return find_closest_known_offset(need, path=path.copy())


def rev_find_offset(node, val):
    """only works for offset lines, not for between"""
    print(node, val)
    start, (x_off, y_off) = val
    start = start[0]
    x, y = coords[start][0] - x_off, coords[start][1] - y_off
    coords[node] = (x, y)
    
    
target = "X"
closest_known = find_closest_known_offset("X")
print(closest_known)
find(closest_known[-1], mapped[closest_known[-1]])

rev_find_offset(closest_known[-2], [closest_known[-1], mapped[closest_known[-1][1]]])

find(closest_known, mapped[target])

print(",".join(map(str, coords[target])))
