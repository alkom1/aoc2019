from intcode import Intcode


with open("11.in.txt", "r") as f:
	INPUT = f.read().split(",")

PROGRAM: list[int] = [int(x) for x in INPUT]
Point = tuple[int,int]

def exec(start_on: int = 0, draw: bool = False):
	painted_panels: set[Point] = set()
	panels: dict[Point,int] = {}
	pos: Point = (0,0)
	panels[pos] = start_on
	direction: Point = (0,1)

	def get_color() -> int:
		return panels.get(pos, 0)
	def set_color(color: int):
		panels[pos] = color
		painted_panels.add(pos)
	def rotate_left(d: Point) -> Point:
		return (-d[1], d[0])
	def rotate_right(d: Point) -> Point:
		return (d[1], -d[0])
	cpu = Intcode(PROGRAM)
	output_index = 0
	while cpu.running:
		# step through until the program wants something from us
		cpu.run()
		# catch up based on output
		while output_index < len(cpu.output):
			set_color(cpu.output[output_index])
			output_index += 1
			turn = cpu.output[output_index]
			output_index += 1
			if turn == 0:
				direction = rotate_left(direction)
			elif turn == 1:
				direction = rotate_right(direction)
			pos = (pos[0] + direction[0], pos[1] + direction[1])
		# give it the color of the current panel
		cpu.insert_input(get_color())
	if draw:
		draw_panels(panels)
	return len(painted_panels)

def draw_panels(panels: dict[Point,int]):
	min_x = min(x for x,_ in panels.keys())
	max_x = max(x for x,_ in panels.keys())
	min_y = min(y for _,y in panels.keys())
	max_y = max(y for _,y in panels.keys())
	for y in range(max_y, min_y-1, -1):
		for x in range(min_x, max_x+1):
			print("⬜" if panels.get((x,y), 0) == 1 else "⬛", end="")
		print()

if __name__ == "__main__":
	print("part one", exec(0, False)) # 1932
	print("part two") # EGHKGJER
	exec(1, True)