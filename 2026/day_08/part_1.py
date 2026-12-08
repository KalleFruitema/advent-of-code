with open("input.txt") as file:
    data = [line.strip().split(":")[-1].strip() for line in file if line.strip() != ""]

pas, start, length = list(data[0]), int(data[1]), int(data[2])

N = 1
while len(pas) <= start + length:
    pas.extend(pas[N-1:N+N-1][::-1])
    N += 1

print("".join(pas[start-1:start-1+length]))
