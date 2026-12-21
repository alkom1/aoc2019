total = 0
with open("1.in.txt", "r") as f:
	INPUT = [int(x) for x in f.readlines()]

non_recursive_total = sum([x // 3 - 2 for x in INPUT])

print("part one", non_recursive_total)

full_total = 0
for v in INPUT:
	mass = v // 3 - 2
	while mass > 0:
		full_total += mass
		mass = mass // 3 - 2

print("part two", full_total)