ChemAmount = tuple[int, str]
REACTIONS: dict[str, tuple[int, tuple[ChemAmount, ...]]] = {}

with open("14.in.txt") as f:
	INPUT = f.read().splitlines()

for line in INPUT:
	left, right = line.split(" => ")
	inputs = left.split(", ")
	output = right.split(" ")
	REACTIONS[output[1]] = (int(output[0]), tuple((int(amount), name) for amount, name in (x.split(" ") for x in inputs)))

def run(f: int) -> int:
	extras: dict[str, int] = {}

	def ore_needed(chem: str, amount: int) -> int:
		if chem == "ORE":
			return amount

		used_extra = min(amount, extras.get(chem, 0))
		amount -= used_extra
		extras[chem] = extras.get(chem, 0) - used_extra
		if amount == 0:
			return 0

		output_amount, inputs = REACTIONS[chem]
		times = -(-amount // output_amount)
		extras[chem] = extras.get(chem, 0) + output_amount * times - amount

		return sum(ore_needed(input_chem, input_amount * times)
			for input_amount, input_chem in inputs)

	return ore_needed("FUEL", f)

T = 1000000000000
def binary_search() -> int:
	low, high = 1, T
	while low < high:
		mid = (low + high + 1) // 2
		if run(mid) <= T:
			low = mid
		else:
			high = mid - 1
	return low

if __name__ == "__main__":
	print("part one", run(1))
	print("part two", binary_search())