with open("5.in.txt", "r") as f:
	INPUT = f.read().split(",")

PROGRAM: list[int] = [int(x) for x in INPUT]

from intcode import Intcode

def part_one():
	intcode = Intcode(PROGRAM)
	intcode.insert_input(1)
	intcode.run()
	return intcode.output[-1]

def part_two():
	intcode = Intcode(PROGRAM)
	intcode.insert_input(5)
	intcode.run()
	return intcode.output[-1]


if __name__ == "__main__":
	print("part one", part_one()) # 15508323
	print("part two", part_two()) # 9006327
