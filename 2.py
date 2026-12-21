with open("2.in.txt", "r") as f:
	INPUT = f.read().split(",")

PROGRAM: list[int] = [int(x) for x in INPUT]

from intcode import Intcode

def part_one():
	intcode = Intcode(PROGRAM)
	intcode.program[1] = 12
	intcode.program[2] = 2
	intcode.run()
	return intcode.program[0]

def part_two():
	for noun in range(100):
		for verb in range(100):
			intcode = Intcode(PROGRAM)
			intcode.program[1] = noun
			intcode.program[2] = verb
			intcode.run()
			if intcode.program[0] == 19690720:
				return 100 * noun + verb

if __name__ == "__main__":
	print("part one", part_one()) # 7210630
	print("part two", part_two()) # 3892

# fun fact: because these puzzles are 7 years old
# and their solutions are widely available,
# the "dumb" ghost suggestions
# are filling out full working solutions
# that was absolutely not the case for the current year