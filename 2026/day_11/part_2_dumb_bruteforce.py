import re

import numpy as np


with open("test_input.txt") as file:
    data = [line.strip() for line in file if line.strip() != ""]


def check_condition(acc, num, sign):
    if sign == ">":
        return acc > num
    else:
        return acc < num


acc = set([2026])
for line in data[::-1]:
    nums = [int(i) for i in re.findall(r".*?(-?[0-9]+).*?", line)]
    sign = re.findall(r"([<>])", line)
    
    prev = set()
    for next_acc in acc:
        if line.startswith("acc = acc"):
            theo_num = next_acc - nums[0]
        else:
            theo_num = nums[0] - next_acc
        
        if len(nums) > 1:
            if not check_condition(theo_num, nums[1], sign[0]):
                if not check_condition(next_acc, nums[1], sign[0]):
                    prev.add(next_acc)
            else:
                prev.add(theo_num)
                if not check_condition(next_acc, nums[1], sign[0]):
                    prev.add(next_acc)
        else:
            prev.add(theo_num)
    acc = prev

print(len(acc))


acc = np.array([2026])
i = 1
for line in data[::-1]:
    print(f"{i}/{len(data)}: {len(acc)}  range: {acc.max() - acc.min() + 1}")
    i += 1
    nums = [int(i) for i in re.findall(r".*?(-?[0-9]+).*?", line)]
    sign = re.findall(r"([<>])", line)
    
    if line.startswith("acc = acc"):
        theo = acc - nums[0]
    else:
        theo = nums[0] - acc
        
    if len(nums) > 1:
        theo_ok = check_condition(theo, nums[1], sign[0])
        not_next_ok = ~check_condition(acc, nums[1], sign[0])
        prev = np.unique(np.concatenate([theo[theo_ok], acc[not_next_ok]]))
    else:
        prev = theo
    acc = prev

print(len(acc))