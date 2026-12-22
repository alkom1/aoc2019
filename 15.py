from collections import deque

from intcode import Intcode


with open("15.in.txt", "r") as f:
	INPUT = f.read().split(",")

PROGRAM: list[int] = [int(x) for x in INPUT]

NORTH = 1
SOUTH = 2
WEST = 3
EAST = 4

DELTAS: dict[int, tuple[int, int]] = {
	NORTH: (0, 1),
	SOUTH: (0, -1),
	WEST: (-1, 0),
	EAST: (1, 0),
}

HIT_WALL = 0
MOVED = 1
FOUND_OXYGEN = 2

Point = tuple[int, int]
UNKNOWN = 0
WALL = 1
EMPTY = 2
OXYGEN = 3

# get_on_grid = lambda p: grid.get(p, UNKNOWN)
neighbors = lambda p: [(p[0], p[1]-1), (p[0], p[1]+1), (p[0]-1, p[1]), (p[0]+1, p[1])]

def bfs_find_nearest_unknown(start: Point, grid: dict[Point, int]) -> list[int]:
	queue = deque([start])
	visited = {start}
	parents: dict[Point, tuple[Point, int] | None] = {start: None}

	while queue:
		current = queue.popleft()
		for direction, (dx, dy) in DELTAS.items():
			neighbor = (current[0] + dx, current[1] + dy)
			if neighbor in visited:
				continue

			cell = grid.get(neighbor, UNKNOWN)
			if cell == WALL:
				continue

			visited.add(neighbor)
			parents[neighbor] = (current, direction)

			if cell == UNKNOWN:
				path: list[int] = []
				position = neighbor
				while True:
					parent = parents[position]
					if parent is None:
						break
					previous, step = parent
					path.append(step)
					position = previous
				path.reverse()
				return path

			queue.append(neighbor)

	return []

def bfs_find_path_to_point(start: Point, target: Point, grid: dict[Point, int]) -> list[int]:
	queue = deque([start])
	visited = {start}
	parents: dict[Point, tuple[Point, int] | None] = {start: None}

	while queue:
		current = queue.popleft()
		for direction, (dx, dy) in DELTAS.items():
			neighbor = (current[0] + dx, current[1] + dy)
			if neighbor in visited:
				continue

			cell = grid.get(neighbor, UNKNOWN)
			if cell == WALL:
				continue

			visited.add(neighbor)
			parents[neighbor] = (current, direction)

			if neighbor == target:
				path: list[int] = []
				position = neighbor
				while True:
					parent = parents[position]
					if parent is None:
						break
					previous, step = parent
					path.append(step)
					position = previous
				path.reverse()
				return path

			queue.append(neighbor)

	return []

def air_floodfill(start: Point, grid: dict[Point, int]) -> int:
	queue = deque([(start, 0)])
	visited = {start}
	maximum_minutes = 0

	while queue:
		current, minutes = queue.popleft()
		grid[current] = OXYGEN
		maximum_minutes = max(maximum_minutes, minutes)

		for dx, dy in DELTAS.values():
			neighbor = (current[0] + dx, current[1] + dy)
			if neighbor in visited:
				continue

			cell = grid.get(neighbor, UNKNOWN)
			if cell not in (EMPTY, OXYGEN):
				continue

			visited.add(neighbor)
			queue.append((neighbor, minutes + 1))

	return maximum_minutes

def draw_grid(grid: dict[Point, int], robot: Point) -> None:
	min_x = min(p[0] for p in grid.keys())
	max_x = max(p[0] for p in grid.keys())
	min_y = min(p[1] for p in grid.keys())
	max_y = max(p[1] for p in grid.keys())

	print("=" * (max_x - min_x + 1))
	for y in range(max_y, min_y - 1, -1):
		row = ""
		for x in range(min_x, max_x + 1):
			p = (x, y)
			if p == robot:
				row += "D"
			elif p == (0, 0):
				row += "S"
			else:
				cell = grid.get(p, UNKNOWN)
				if cell == UNKNOWN:
					row += " "
				elif cell == WALL:
					row += "#"
				elif cell == EMPTY:
					row += "."
				elif cell == OXYGEN:
					row += "O"
		print(row)

def run() -> tuple[int, int]:
	grid: dict[Point, int] = {(0, 0): EMPTY}
	robot: Point = (0, 0)
	oxygen: Point = (0, 0)

	cpu = Intcode(PROGRAM)
	cpu.run()
	while cpu.running:
		# input a direction
		direction = bfs_find_nearest_unknown(robot, grid)
		if len(direction) == 0:
			break
		cpu.insert_input(direction[0])
		# let it run
		cpu.run()

		# read the result
		status_code = cpu.output[-1]
		if status_code == HIT_WALL:
			# mark the wall
			delta = DELTAS[direction[0]]
			wall = (robot[0] + delta[0], robot[1] + delta[1])
			grid[wall] = WALL
		elif status_code == MOVED:
			# mark the empty space
			delta = DELTAS[direction[0]]
			robot = (robot[0] + delta[0], robot[1] + delta[1])
			grid[robot] = EMPTY
		elif status_code == FOUND_OXYGEN:
			# mark the oxygen system
			delta = DELTAS[direction[0]]
			robot = (robot[0] + delta[0], robot[1] + delta[1])
			grid[robot] = OXYGEN
			oxygen = robot
		# draw_grid(grid, robot)
	path = bfs_find_path_to_point((0, 0), oxygen, grid)
	t = air_floodfill(oxygen, grid)
	return len(path), t

if __name__ == "__main__":
	part_one, part_two = run()
	print("part one", part_one)
	print("part two", part_two)