with open("3.in.txt", "r") as f:
	WIRE1 = f.readline().strip().split(",")
	WIRE2 = f.readline().strip().split(",")

Point = tuple[int, int]
wire1: Point = (0, 0)
wire2: Point = (0, 0)
occupied: set[Point] = set()

DIRVERS = {
	"U": (0, 1),
	"D": (0, -1),
	"L": (-1, 0),
	"R": (1, 0),
}

# dumb bruteforce solution
for step in WIRE1:
	direction = step[0]
	vector = DIRVERS[direction]
	length = int(step[1:])
	for _ in range(length):
		wire1 = (wire1[0] + vector[0], wire1[1] + vector[1])
		occupied.add(wire1)

overlaps: set[Point] = set()
for step in WIRE2:
	direction = step[0]
	vector = DIRVERS[direction]
	length = int(step[1:])
	for _ in range(length):
		wire2 = (wire2[0] + vector[0], wire2[1] + vector[1])
		if wire2 in occupied:
			overlaps.add(wire2)

print("part one", min(abs(x) + abs(y) for x, y in overlaps))
