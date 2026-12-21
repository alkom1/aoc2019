with open("3.in.txt", "r") as f:
	WIRE1 = f.readline().strip().split(",")
	WIRE2 = f.readline().strip().split(",")

Point = tuple[int, int]
wire1: Point = (0, 0)
wire1_step_counter = 0
wire1_steps: dict[Point, int] = {}
wire2: Point = (0, 0)
wire2_step_counter = 0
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
		wire1_step_counter += 1
		if wire1 not in wire1_steps:
			wire1_steps[wire1] = wire1_step_counter

overlaps: set[int] = set()
for step in WIRE2:
	direction = step[0]
	vector = DIRVERS[direction]
	length = int(step[1:])
	for _ in range(length):
		wire2 = (wire2[0] + vector[0], wire2[1] + vector[1])
		wire2_step_counter += 1
		if wire2 in occupied and wire1_steps[wire2] + wire2_step_counter not in overlaps:
			overlaps.add(wire1_steps[wire2] + wire2_step_counter)

print("part two", min(overlaps))
