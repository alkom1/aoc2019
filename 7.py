from itertools import permutations

from intcode import Intcode

with open("7.in.txt", "r") as f:
	INPUT = f.read().split(",")

PROGRAM = [int(x) for x in INPUT]

def execute_combo(settings: tuple[int,...]) -> int:
	n = len(settings)
	amps = [Intcode(PROGRAM) for _ in range(n)]
	inp = 0

	for i, amp in enumerate(amps):
		amp.insert_input(settings[i])
		amp.insert_input(inp)
		amp.run()
		inp = amp.output[-1]

	return inp

def execute_combo_two(settings: tuple[int,...]) -> int:
	n = len(settings)
	amps = [Intcode(PROGRAM) for _ in range(n)]
	inp = 0
	i = 0
	while True:
		amp = amps[i % n]
		if not amp.running:
			break
		if i < n:
			amp.insert_input(settings[i])
		amp.insert_input(inp)
		amp.run()
		inp = amp.output[-1]
		i += 1

	return inp


def part_one():
	return max(execute_combo(settings) for settings in permutations(range(5)))

def part_two():
	return max(execute_combo_two(settings) for settings in permutations(range(5, 10)))

if __name__ == "__main__":
	print("part one", part_one()) # 844468
	print("part two", part_two()) # 4215746