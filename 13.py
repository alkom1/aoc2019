from intcode import Intcode


with open("13.in.txt", "r") as f:
	INPUT = f.read().split(",")

PROGRAM: list[int] = [int(x) for x in INPUT]
Point = tuple[int,int]

"""
0 is an empty tile. No game object appears in this tile.
1 is a wall tile. Walls are indestructible barriers.
2 is a block tile. Blocks can be broken by the ball.
3 is a horizontal paddle tile. The paddle is indestructible.
4 is a ball tile. The ball moves diagonally and bounces off objects.
"""

def reconstruct_game(output: list[int]) -> tuple[dict[Point,int],int]:
	score = 0
	panels: dict[Point,int] = {}
	for i in range(0, len(output), 3):
		x = output[i]
		y = output[i+1]
		tile_id = output[i+2]
		if x < 0:
			score = tile_id
			continue
		panels[(x,y)] = tile_id
	return panels, score

def get_next_move(board: dict[Point,int]) -> int:
	ball = next((x,y) for (x,y),tile in board.items() if tile == 4)
	paddle = next((x,y) for (x,y),tile in board.items() if tile == 3)
	if ball[0] < paddle[0]:
		return -1
	elif ball[0] > paddle[0]:
		return 1
	else:
		return 0

def part_one():
	cpu = Intcode(PROGRAM)
	cpu.run()
	board, _ = reconstruct_game(cpu.output)
	return sum(1 for tile in board.values() if tile == 2)

def part_two():
	cpu = Intcode(PROGRAM)
	cpu.program[0] = 2
	while cpu.running:
		cpu.run()
		# we should be caching the board state here
		cpu.insert_input(get_next_move(reconstruct_game(cpu.output)[0]))
	_, score = reconstruct_game(cpu.output)
	# print(cpu.input) for replays
	return score

def draw_panels(panels: dict[Point,int]):
	min_x = min(x for x,_ in panels.keys())
	max_x = max(x for x,_ in panels.keys())
	min_y = min(y for _,y in panels.keys())
	max_y = max(y for _,y in panels.keys())
	for y in range(max_y, min_y-1, -1):
		for x in range(min_x, max_x+1):
			v = panels.get((x,y), 0)
			if v == 0:
				print("⬛", end="")
			elif v == 1:
				print("🟫", end="")
			elif v == 2:
				print("🟥", end="")
			elif v == 3:
				print("🟦", end="")
			elif v == 4:
				print("⚪", end="")
			else:
				print("?", end="")
		print()

if __name__ == "__main__":
	print("part one", part_one()) # 273
	print("part two", part_two()) # 13140