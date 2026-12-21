class Intcode:
	def __init__(self, program: list[int]):
		self.program = program.copy()
		self.pointer = 0
		self.running = True
		self.input: list[int] = []
		self.input_pointer = 0
		self.waiting_for_input = False
		self.output: list[int] = []
		self.relative_base = 0

	def read(self, n: int = 1) -> tuple[int,...]:
		values = tuple(self.program[self.pointer:self.pointer+n])
		self.pointer += n
		return values

	def read_memory(self, address: int, mode: int) -> int:
		if mode == 1:
			return address
		address = address if mode == 0 else self.relative_base + address
		if address >= len(self.program):
			return 0
		return self.program[address]

	def write_memory(self, address: int, value: int, mode: int):
		address = address if mode == 0 else self.relative_base + address
		if address >= len(self.program):
			self.program.extend([0] * (address - len(self.program) + 1))
		self.program[address] = value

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
			m1, m2, mout = extract_parameter_modes(full_opcode, 3)
			self.write_memory(out, self.read_memory(in1, m1) + self.read_memory(in2, m2), mout)
		elif opcode == 2:
			in1, in2, out = self.read(3)
			m1, m2, mout = extract_parameter_modes(full_opcode, 3)
			self.write_memory(out, self.read_memory(in1, m1) * self.read_memory(in2, m2), mout)
		elif opcode == 3:
			out = self.read(1)[0]
			mout = extract_parameter_modes(full_opcode, 1)[0]
			val = self.read_input()
			if val is not None:
				self.write_memory(out, val, mout)
			else:
				self.pointer -= 2
				self.waiting_for_input = True
		elif opcode == 4:
			out = self.read(1)[0]
			mout = extract_parameter_modes(full_opcode, 1)[0]
			self.output.append(self.read_memory(out, mout))
		elif opcode == 5:
			in1, in2 = self.read(2)
			m1, m2 = extract_parameter_modes(full_opcode, 2)
			if self.read_memory(in1, m1) != 0:
				self.pointer = self.read_memory(in2, m2)
		elif opcode == 6:
			in1, in2 = self.read(2)
			m1, m2 = extract_parameter_modes(full_opcode, 2)
			if self.read_memory(in1, m1) == 0:
				self.pointer = self.read_memory(in2, m2)
		elif opcode == 7:
			in1, in2, out = self.read(3)
			m1, m2, mout = extract_parameter_modes(full_opcode, 3)
			self.write_memory(out, int(self.read_memory(in1, m1) < self.read_memory(in2, m2)), mout)
		elif opcode == 8:
			in1, in2, out = self.read(3)
			m1, m2, mout = extract_parameter_modes(full_opcode, 3)
			self.write_memory(out, int(self.read_memory(in1, m1) == self.read_memory(in2, m2)), mout)
		elif opcode == 9:
			in1 = self.read(1)[0]
			m1 = extract_parameter_modes(full_opcode, 1)[0]
			self.relative_base += self.read_memory(in1, m1)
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