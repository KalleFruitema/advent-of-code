from collections import deque
import re


with open("input.txt") as file:
    commands = re.findall(r"\[(.+?)\]", file.read().strip())

buttons = []

for c in commands:
    if c.isnumeric():
        buttons.append(lambda x, c=c: int(f"{x}{c}"))
    elif c[0] == '*':
        buttons.append(lambda x, n=int(c[1:]): x * n)
    elif c[0] == '/':
        buttons.append(lambda x, n=int(c[1:]): x // n)
    elif "->" in c:
        a, b = c.split("->")
        buttons.append(lambda x, a=a, b=b: int(str(x).replace(a, b)))
    elif c == "oct":
        buttons.append(lambda x: int(oct(x)[2:]))
    elif c == "bksp":
        buttons.append(lambda x: int(str(x)[:-1] or 0))

possible = set()

pq = deque([0])

while pq:
    value = pq.popleft()
    
    for func in buttons:
        n_value = func(value)
        if n_value >= 10000:
            continue
        if n_value not in possible:
            possible.add(n_value)
            pq.append(n_value)

print(sum(possible))