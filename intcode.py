class Intcode:
	def __init__(self, program: list[int]):
		self.program = program.copy()
		self.pointer = 0
		self.running = True
		self.input: list[int] = []
		self.input_pointer = 0
		self.waiting_for_input = False
		self.output: list[int] = []

	def read(self, n: int = 1) -> tuple[int,...]:
		values = tuple(self.program[self.pointer:self.pointer+n])
		self.pointer += n
		return values

	def interpret_parameter(self, mode: int, parameter: int) -> int:
		if mode == 0:
			return self.program[parameter]
		elif mode == 1:
			return parameter
		else:
			raise ValueError(f"Unknown parameter mode {mode}")

	def read_input(self) -> int|None:
		if self.input_pointer < len(self.input):
			value = self.input[self.input_pointer]
			self.input_pointer += 1
			return value
		return None

	def insert_input(self, value: int):
		self.input.append(value)
		self.waiting_for_input = False

	def step(self):
		full_opcode = self.read(1)[0]
		opcode = full_opcode % 100
		if opcode == 1:
			in1, in2, out = self.read(3)
			m1, m2 = extract_parameter_modes(full_opcode, 2)
			self.program[out] = self.interpret_parameter(m1, in1) + self.interpret_parameter(m2, in2)
		elif opcode == 2:
			in1, in2, out = self.read(3)
			m1, m2 = extract_parameter_modes(full_opcode, 2)
			self.program[out] = self.interpret_parameter(m1, in1) * self.interpret_parameter(m2, in2)
		elif opcode == 3:
			out = self.read(1)[0]
			val = self.read_input()
			if val is not None:
				self.program[out] = val
			else:
				self.pointer -= 2
				self.waiting_for_input = True
		elif opcode == 4:
			out = self.read(1)[0]
			m1 = extract_parameter_modes(full_opcode, 1)[0]
			self.output.append(self.interpret_parameter(m1, out))
		elif opcode == 5:
			in1, in2 = self.read(2)
			m1, m2 = extract_parameter_modes(full_opcode, 2)
			if self.interpret_parameter(m1, in1) != 0:
				self.pointer = self.interpret_parameter(m2, in2)
		elif opcode == 6:
			in1, in2 = self.read(2)
			m1, m2 = extract_parameter_modes(full_opcode, 2)
			if self.interpret_parameter(m1, in1) == 0:
				self.pointer = self.interpret_parameter(m2, in2)
		elif opcode == 7:
			in1, in2, out = self.read(3)
			m1, m2 = extract_parameter_modes(full_opcode, 2)
			self.program[out] = int(self.interpret_parameter(m1, in1) < self.interpret_parameter(m2, in2))
		elif opcode == 8:
			in1, in2, out = self.read(3)
			m1, m2 = extract_parameter_modes(full_opcode, 2)
			self.program[out] = int(self.interpret_parameter(m1, in1) == self.interpret_parameter(m2, in2))
		elif opcode == 99:
			self.running = False
		else:
			raise ValueError(f"Unknown opcode {opcode}")

	def run(self):
		while self.running and not self.waiting_for_input:
			self.step()

def extract_parameter_modes(opcode: int, n: int = 1) -> tuple[int,...]:
	opcode_str = str(opcode).zfill(n + 2)
	return tuple(int(mode) for mode in reversed(opcode_str[:-2]))