import re


with open("input.txt") as file:
    data = [line.strip() for line in file if line.strip() != ""]

acc = 2026
for line in data:
    nums = re.findall(r".*?(-?[0-9]+).*?", line)
    sign = re.findall(r"([<>])", line)
    if len(nums) > 1:
        if sign[0] == ">":
            expr = acc > int(nums[1])
        else:
            expr = acc < int(nums[1])
        if not expr:
            continue
    if line.startswith("acc = acc"):
        acc = acc + int(nums[0])
    else:
        acc = int(nums[0]) - acc
print(acc)