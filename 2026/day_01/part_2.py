from functools import reduce
from operator import mul
from collections import Counter


with open("input.txt") as file:
    data = [int(line.strip()) for line in file if line.strip() != ""]

print(reduce(mul, [i[0] for i in sorted(Counter(data).items(), key=lambda x: x[1])[:3]]))
print(sorted(Counter(data).items(), key=lambda x: x[1])[:3])