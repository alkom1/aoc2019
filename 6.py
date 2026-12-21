from collections import deque


with open("6.in.txt", "r") as f:
	INPUT = f.readlines()

objects: set[str] = set()
is_orbited_by: dict[str, set[str]] = {}
orbits: dict[str, str] = {}
distance_to_center: dict[str, int] = {}

for line in INPUT:
	line = line.strip()
	if not line:
		continue
	a, b = line.split(")")
	objects.add(a)
	objects.add(b)
	if a not in is_orbited_by:
		is_orbited_by[a] = set()
	is_orbited_by[a].add(b)
	orbits[b] = a

distance_to_center["COM"] = 0
q = deque()
q.append("COM")

while q:
	current = q.popleft()
	for obj in is_orbited_by.get(current, []):
		distance_to_center[obj] = distance_to_center[current] + 1
		q.append(obj)

print("part one", sum(distance_to_center.values()))

start = orbits["YOU"]
end = orbits["SAN"]

q = deque()
q.append((start, 0))
visited: set[str] = set()

while q:
	current, distance = q.popleft()
	if current in visited:
		continue
	visited.add(current)
	if current == end:
		print("part two", distance)
		break
	for obj in is_orbited_by.get(current, []):
		q.append((obj, distance + 1))
	if current in orbits:
		q.append((orbits[current], distance + 1))