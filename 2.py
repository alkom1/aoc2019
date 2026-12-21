with open("2.in.txt", "r") as f:
	INPUT = f.read().split(",")

PROGRAM: list[int] = [int(x) for x in INPUT]

class Intcode:
	def __init__(self, program: list[int]):
		self.program = program.copy()
		self.pointer = 0
		self.running = True

	def read_instruction(self)-> tuple[int, int, int, int]:
		opcode, in1, in2, out = self.program[self.pointer:self.pointer + 4]
		self.pointer += 4
		return opcode, in1, in2, out

	def step(self):
		opcode, in1, in2, out = self.read_instruction()
		if opcode == 1:
			self.program[out] = self.program[in1] + self.program[in2]
		elif opcode == 2:
			self.program[out] = self.program[in1] * self.program[in2]
		elif opcode == 99:
			self.running = False
		else:
			raise ValueError(f"Unknown opcode {opcode}")

	def run(self):
		while self.running:
			self.step()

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
	print("part one", part_one())
	print("part two", part_two())

# fun fact: because these puzzles are 7 years old
# and their solutions are widely available,
# the "dumb" ghost suggestions
# are filling out full working solutions
# that was absolutely not the case for the current year