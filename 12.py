from math import lcm

with open("12.in.txt") as f:
	INPUT = f.readlines()

Vec3 = tuple[int, int, int]
State = tuple[list[Vec3], list[Vec3]]
POSITIONS: list[Vec3] = [tuple(map(lambda x: int(x.split("=")[1]), line.strip().replace("<", "").replace(">", "").split(","))) for line in INPUT] # type: ignore

def total_energy(positions: list[Vec3], velocities: list[Vec3]) -> int:
	total = 0
	for i in range(len(positions)):
		potential_energy = sum(abs(x) for x in positions[i])
		kinetic_energy = sum(abs(x) for x in velocities[i])
		total += potential_energy * kinetic_energy
	return total

def part_one() -> int:
	velocities: list[Vec3] = [(0, 0, 0) for _ in range(len(POSITIONS))]
	positions = POSITIONS.copy()

	def velocity_delta(pos1: Vec3, pos2: Vec3) -> Vec3:
		return (
			1 if pos1[0] < pos2[0] else -1 if pos1[0] > pos2[0] else 0,
			1 if pos1[1] < pos2[1] else -1 if pos1[1] > pos2[1] else 0,
			1 if pos1[2] < pos2[2] else -1 if pos1[2] > pos2[2] else 0,
		)

	for _ in range(1000):
		# apply gravity
		for i in range(len(positions)):
			for j in range(len(positions)):
				if i == j:
					continue
				delta = velocity_delta(positions[i], positions[j])
				velocities[i] = (
					velocities[i][0] + delta[0],
					velocities[i][1] + delta[1],
					velocities[i][2] + delta[2],
				)

		# apply velocity
		for i in range(len(positions)):
			positions[i] = (
					positions[i][0] + velocities[i][0],
					positions[i][1] + velocities[i][1],
					positions[i][2] + velocities[i][2],
				)
	return total_energy(positions, velocities)

def axis_period(axis: int) -> int:
	positions = [moon[axis] for moon in POSITIONS]
	velocities = [0] * len(positions)
	initial_positions = tuple(positions)
	steps = 0

	while True:
		for i in range(len(positions)):
			for j in range(i + 1, len(positions)):
				if positions[i] < positions[j]:
					velocities[i] += 1
					velocities[j] -= 1
				elif positions[i] > positions[j]:
					velocities[i] -= 1
					velocities[j] += 1

		for i in range(len(positions)):
			positions[i] += velocities[i]

		steps += 1
		if tuple(positions) == initial_positions and all(v == 0 for v in velocities):
			return steps

if __name__ == "__main__":
	print("part one", part_one())
	print("part two", lcm(*[axis_period(axis) for axis in range(3)]))