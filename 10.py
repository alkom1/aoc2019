from math import gcd, atan2, pi
from functools import reduce

with open("10.in.txt", "r") as f:
	INPUT = f.read().splitlines()

Point = tuple[int, int]
ASTEROIDS: set[Point] = set()
BEST_ASTEROID: Point = (0, 0)

for y, line in enumerate(INPUT):
	for x, char in enumerate(line):
		if char == "#":
			ASTEROIDS.add((x, y))

def normalize(vector: Point) -> Point:
	divisor = reduce(gcd, vector)
	return (vector[0] // divisor, vector[1] // divisor)

def part_one() -> int:
	global BEST_ASTEROID
	best = 0
	for a in ASTEROIDS:
		angles: set[Point] = set()
		for b in ASTEROIDS:
			if a == b:
				continue
			dx, dy = b[0] - a[0], b[1] - a[1]
			angles.add(normalize((dx, dy)))
		if len(angles) > best:
			best = len(angles)
			BEST_ASTEROID = a
	return best

def part_two() -> int:
	asteroids = ASTEROIDS.copy()
	asteroids.remove(BEST_ASTEROID)
	angles: dict[float, list[tuple[Point, int]]] = {}
	for a in asteroids:
		dx, dy = a[0] - BEST_ASTEROID[0], a[1] - BEST_ASTEROID[1]
		angle = atan2(dy, dx)
		if angle not in angles:
			angles[angle] = []
		angles[angle].append((a, dx * dx + dy * dy))
	shooting_order = sorted(angles.keys(), key=lambda a: (a + pi / 2) % (2 * pi))
	count = 0
	for angle in shooting_order:
		if not angles[angle]:
			continue
		angles[angle].sort(key=lambda x: x[1])
		asteroid, _ = angles[angle].pop(0)
		count += 1
		if count == 200:
			return asteroid[0] * 100 + asteroid[1]
	return -1

if __name__ == "__main__":
	print("part one", part_one())
	print("part two", part_two())