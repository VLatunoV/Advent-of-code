import os

input_file = os.path.join(os.path.dirname(__file__), 'input02.txt')
with open(input_file) as f:
	way = f.read().splitlines()[0]

COLOR_ORDER = 'roygbv'
COLOR_ID = {color: COLOR_ORDER.index(color) for color in COLOR_ORDER}
NUM_COLORS = len(COLOR_ID)

def distance(x, y):
	return 1 + ((y - x - 1) % NUM_COLORS)

def solve_part1():
	result = 0
	current_pos = COLOR_ID['r']
	for w in way:
		next_pos = COLOR_ID[w]
		result += distance(current_pos, next_pos)
		current_pos = next_pos
	return result

def solve_part2():
	result = 0
	counts = [0] * NUM_COLORS
	for w in way:
		counts[COLOR_ID[w]] += 1

	last_pos = COLOR_ID['r']
	next_pos = last_pos
	result += counts[last_pos] * NUM_COLORS
	for _ in range(NUM_COLORS-1):
		next_pos = (next_pos - 1) % NUM_COLORS
		if counts[next_pos] == 0:
			continue
		result += distance(last_pos, next_pos) + (counts[next_pos]-1) * NUM_COLORS
		last_pos = next_pos

	return result

print('Part 1:', solve_part1()) # 3582
print('Part 2:', solve_part2()) # 5695
