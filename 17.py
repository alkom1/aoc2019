from intcode import Intcode


with open("17.in.txt", "r") as f:
	INPUT = f.read().split(",")

PROGRAM: list[int] = [int(x) for x in INPUT]

def part_one():
	cpu = Intcode(PROGRAM)
	cpu.run()
	# print(cpu.output)
	print("\n".join("".join(row) for row in get_grid(cpu.output)))
	return sum(x * y for x, y in find_intersections(get_grid(cpu.output)))

def find_intersections(grid: list[list[str]]) -> list[tuple[int, int]]:
	intersections = []
	for y in range(1, len(grid) - 1):
		for x in range(1, len(grid[y]) - 1):
			if grid[y][x] == "#":
				if (
					grid[y - 1][x] == "#"
					and grid[y + 1][x] == "#"
					and grid[y][x - 1] == "#"
					and grid[y][x + 1] == "#"
				):
					intersections.append((x, y))
	return intersections

def get_grid(output: list[int]):
	grid = []
	row = []
	for x in output:
		if x == 10:
			if row:
				grid.append(row)
				row = []
		else:
			row.append(chr(x))
	return grid


if __name__ == "__main__":
	print("part one", part_one())