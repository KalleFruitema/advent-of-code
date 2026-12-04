with open("input.txt") as file:
    data = [line.strip() for line in file if line.strip() != ""]


def count_print(print_len, label):
    count_dict = {i: set() for i in range(print_len)}
    for i, col in enumerate(label):
        if col == "?":
            continue
        count_dict[i % print_len].add(col)
        if len(count_dict[i % print_len]) > 1:
            return False
    return True


cost = 0

for line in data:
    all_cols = set([i for i in line if i != "?"])
    
    if not all_cols or len(all_cols) == 1:
        cost += 1
        continue

    for i in range(len(all_cols), len(line)+1):
        if count_print(i, line):
            cost += i
            break

print(cost)