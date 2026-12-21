from intcode import Intcode

with open("9.in.txt", "r") as f:
	INPUT = f.read().split(",")

PROGRAM: list[int] = [int(x) for x in INPUT]

def exec(val: int) -> int:
	cpu = Intcode(PROGRAM)
	cpu.insert_input(val)
	cpu.run()
	return cpu.output[-1]

if __name__ == "__main__":
	print("part one", exec(1)) # 2465411646
	print("part two", exec(2)) # 69781