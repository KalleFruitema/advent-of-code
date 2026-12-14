"""theoretical search script to solve part 2

it doesnt work because you have to do stupid math because there are lines
where there are more than 1 unknowns
>took me way too long to figure that out
"""


import re
import sys


sys.setrecursionlimit(99999)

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

mapped = {}
all_nodes = set()

for line in data:
    if "from" in line:
        node, x_off, y_off, start = re.findall(r"([A-Z]+).*?([-\+0-9]+),([-\+0-9]+).*?([A-Z]+)", line)[0]
        mapped[node] = [[start], [int(x_off), int(y_off)]]
        [all_nodes.add(n) for n in (node, start)]
    elif "between" in line:
        node, b1, b2 = re.findall(r"([A-Z]+).*?([A-Z]+).*?([A-Z]+)", line)[0]
        mapped[node] = [[b1, b2]]
        [all_nodes.add(n) for n in (node, b1, b2)]
        
rev_mapped = {}

for node in all_nodes:
    for k, val in mapped.items():
        if node in val[0]:
            rev_mapped.setdefault(node, []).append([k, *val])


def solve_normal(node, val):
    """
    val: 
        B: [[A, C]]
        D: [[E], [1, 2]]
    """
    
    if len(val) == 2: # offset
        start, (x_off, y_off) = val
        start = start[0]
        x, y = coords[start][0] + x_off, coords[start][1] + y_off
        coords[node] = (x, y)
    else: # between
        b1, b2 = val[0]
        diff_x, diff_y = abs(coords[b1][0] - coords[b2][0]), abs(coords[b1][1] - coords[b2][1])
        x = min(coords[b1][0], coords[b2][0]) + diff_x // 2 
        y = min(coords[b1][1], coords[b2][1]) + diff_y // 2
        coords[node] = (x, y)


def solve_reverse(node, val):
    """
    val: 
        A: [B, [A, C]]
        E: [D, [E], [1, 2]]
    """
    
    if len(val[1]) > 1: # between
        b, (a, c) = val
        mx, my = coords[b]
        if node == a:
            ox, oy = coords[c]
        else:
            ox, oy = coords[a]
        diff_x, diff_y = mx - ox, my - oy
        x, y = mx + diff_x, my + diff_y
        coords[node] = (x, y)
    else: # offset
        start, (want,), (dx, dy) = val
        x, y = coords[start][0] - dx, coords[start][1] - dy
        coords[node] = (x, y)


def find(node, val, path: set=set()):
    if node in path:
        return False
    path = path | {node}
    
    if isinstance(val[0], list):
        needed = val[0]
    elif len(val[1]) > 1:
        needed = [val[0]] + [v for v in val[1] if v != node]
    else:
        needed = [val[0]]

    for i in (i for i in needed if i not in coords.keys()):
        if i in mapped.keys() and find(i, mapped[i], path):
            continue
        if not any(find(i, val, path) for val in rev_mapped.get(i, [])):
            return False
    
    if isinstance(val[0], list):
        solve_normal(node, val)
    else:
        solve_reverse(node, val)
    return True
        

target = "X"

find(target, mapped[target])

print(",".join(map(str, coords[target])))
