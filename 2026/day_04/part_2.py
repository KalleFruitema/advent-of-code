with open("input.txt") as file:
    data = "".join([line.strip() for line in file if line.strip() != ""])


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
all_cols = set([i for i in data if i != "?"])

for i in range(len(all_cols), len(data)+1):
    if count_print(i, data):
        cost += i
        break

print(cost)