import os

input_file = os.path.join(os.path.dirname(__file__), 'input01.txt')
with open(input_file) as f:
	lines = f.read().splitlines()
	numbers = list(map(int, lines))

def get_counts():
	counts = {x: 0 for x in numbers}
	for n in numbers:
		counts[n] += 1
	return sorted(counts.items(), key=lambda x: x[1])

def solve_part1():
	counts = get_counts()
	return counts[-1][0] * counts[-2][0] * counts[-3][0]
def solve_part2():
	counts = get_counts()
	return counts[0][0] * counts[1][0] * counts[2][0]

print('Part 1:', solve_part1()) # 145344468
print('Part 2:', solve_part2()) # 11290448
