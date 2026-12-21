with open("8.in.txt", "r") as f:
	INPUT = f.read().strip()

WIDTH = 25
HEIGHT = 6
LAYER_SIZE = WIDTH * HEIGHT
NUM_LAYERS = len(INPUT) // LAYER_SIZE

def part_one():
	LAYERS = [INPUT[i:i+LAYER_SIZE] for i in range(0, len(INPUT), LAYER_SIZE)]
	min_layer = min(LAYERS, key=lambda layer: layer.count("0"))
	return min_layer.count("1") * min_layer.count("2")


# 0 is black, 1 is white, and 2 is transparent

def part_two():
	batches = [INPUT[i::LAYER_SIZE] for i in range(LAYER_SIZE)]
	image = [next(v for v in batches[i] if v[0] != "2") for i in range(LAYER_SIZE)]
	print_image(image)

def print_image(image: list[str]):
	for i in range(HEIGHT):
		row = image[i*WIDTH:(i+1)*WIDTH]
		print("".join(row).replace("0", " ").replace("1", "#"))

if __name__ == "__main__":
	print("part one", part_one())
	print("part two")
	part_two()