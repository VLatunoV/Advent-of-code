import os

input_file = os.path.join(os.path.dirname(__file__), 'input04.txt')
with open(input_file) as f:
	lines = f.read().splitlines()

COLORS = 'roygbv'

def solve_barcode(barcode):
	positions = {color: [] for color in COLORS}
	for idx in range(len(barcode)):
		color = barcode[idx]
		if color != '?':
			positions[color].append(idx)

	num_used_color = sum(bool(len(col)) for col in positions.values())
	if num_used_color == 0:
		return 1

	for length in range(num_used_color, len(barcode)):
		required_positions = {color: set() for color in COLORS}
		for col, pos in positions.items():
			for p in pos:
				required_positions[col].add(p % length)
		combined_required = set()
		for req in required_positions.values():
			combined_required.update(req)

		if len(combined_required) == sum(len(req) for req in required_positions.values()):
			return length

	return len(barcode)

def solve_part1():
	return sum(solve_barcode(barcode) for barcode in lines)

def solve_part2():
	return solve_barcode("".join(lines))

print('Part 1:', solve_part1()) # 7971
print('Part 2:', solve_part2()) # 1655
