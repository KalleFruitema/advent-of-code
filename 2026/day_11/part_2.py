import re


with open("input.txt") as file:
    data = [line.strip() for line in file if line.strip() != ""]
    

def check_condition(acc, num, sign):
    if sign == ">":
        return acc > num
    else:
        return acc < num


def get_theo_num(acc, num, line):
    if line.startswith("acc = acc"):
        return acc - nums[0]
    else:
        return nums[0] - acc
    
    
def merge_ranges(ranges):
    ranges = sorted(ranges)
    i = 0
    while i < len(ranges) - 1:
        lo, hi = ranges[i]
        lo2, hi2 = ranges[i+1]
        if hi + 1 >= lo2:
            [ranges.pop(i) for _ in range(2)]
            ranges.insert(i, (lo, max(hi, hi2)))
        else:
            i += 1
    return ranges


acc = [(2026, 2026)]
for line in data[::-1]:
    nums = [int(i) for i in re.findall(r".*?(-?[0-9]+).*?", line)]
    sign = re.findall(r"([<>])", line)
    
    prev = []
    for lo, hi in acc:
        theo_low = get_theo_num(lo, nums[0], line)
        theo_high = get_theo_num(hi, nums[0], line)
        theo_low, theo_high = sorted((theo_low, theo_high))
        
        if len(nums) > 1:
            if sign[0] == ">":
                if check_condition(theo_high, nums[1], sign[0]):
                    prev.append((max(theo_low, nums[1] + 1), theo_high))
                if not check_condition(lo, nums[1], sign[0]):
                    prev.append((lo, min(hi, nums[1])))
            else:
                if check_condition(theo_low, nums[1], sign[0]):
                    prev.append((theo_low, min(theo_high, nums[1] - 1)))
                if not check_condition(hi, nums[1], sign[0]):
                    prev.append((max(lo, nums[1]), hi))
        else:
            prev.append((theo_low, theo_high))
            
    acc = merge_ranges(prev)


total = sum(hi - lo + 1 for lo, hi in acc)
print(total)