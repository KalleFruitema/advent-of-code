from functools import reduce
from operator import mul
from collections import Counter


with open("input.txt") as file:
    data = [int(line.strip()) for line in file if line.strip() != ""]

print(reduce(mul, [i[0] for i in Counter(data).most_common(n=3)]))