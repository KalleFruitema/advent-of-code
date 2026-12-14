import re
import sympy as sp


target = "X"

with open("input.txt") as file:
    data = [line.strip() for line in file if line.strip() != ""]
    
# 'mapped' structure. a node can have multiple definitions
# a: [[[b, c]], ...]
# d: [[[e], [1, 2]], ...]
# f: [[[], [3, 4]], ...]

mapped = {}
all_nodes = set()

for line in data:
    if "from" in line:
        node, x_off, y_off, start = re.findall(r"([A-Z]+).*?([-\+0-9]+),([-\+0-9]+).*?([A-Z]+)", line)[0]
        mapped.setdefault(node, []).append([[start], [int(x_off), int(y_off)]])
        [all_nodes.add(n) for n in (node, start)]
    elif "between" in line:
        node, b1, b2 = re.findall(r"([A-Z]+).*?([A-Z]+).*?([A-Z]+)", line)[0]
        mapped.setdefault(node, []).append([[b1, b2]])
        [all_nodes.add(n) for n in (node, b1, b2)]
    else:
        node, x, y = re.findall(r"([A-Z]+).*?([0-9]+),([0-9]+)", line)[0]
        mapped.setdefault(node, []).append([[], [int(x), int(y)]])

ans = []
for axis in (0, 1):
    S = {n: sp.Symbol(n) for n in all_nodes}
    equations = []
    for k, val in mapped.items():
        for v in val:
            if len(v[0]) > 1:
                b1, b2 = v[0]
                eq = sp.Eq(S[b1] + S[b2], S[k] * 2)
            elif len(v[0]) == 1:
                s = v[0][0]
                offset = v[1][axis]
                eq = sp.Eq(S[s] + offset, S[k])
            else:
                num = v[1][axis]
                eq = sp.Eq(S[k], num)
            equations.append(eq)

    syms = list(S.values())
    sol = list(sp.linsolve(equations, syms))[0]
    ans.append(sol[syms.index(S[target])])

print(",".join(map(str, ans)))