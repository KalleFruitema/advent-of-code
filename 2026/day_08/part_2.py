import math


with open("input.txt") as file:
    data = [line.strip().split(":")[-1].strip() for line in file if line.strip() != ""]

pas, start, length = list(data[0]), int(data[1]), int(data[2])

ans = []
for pos in (100000000000000 + start + i for i in range(length)):
    prev_pos = pos
    while prev_pos > len(pas):
        # reverse gauss summation formula
        n = math.ceil((math.sqrt(1 + 8*(prev_pos - len(pas))) - 1) / 2) # step n: contains prev_pos
        before_n = len(pas) + (n-1)*n//2 # gauss summation formula (+offset) | amount of chars before step n
        rel_pos = prev_pos - before_n - 1 # where this specific char sits inside step n
        prev_pos = n + n - 1 - rel_pos # pos of copy origin of last letter step n - 1 - rel_pos
        # | position in string copied from for prev_pos in step n (start from max because it reverse copies)
        
        # i went to position in step of origin, now repeat to find its origin until i reach
        # a number i can index from pas (-1 because num 60 is actually index 59)
    ans.append(pas[prev_pos - 1])

print("".join(map(str, ans)))
