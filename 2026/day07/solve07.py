import os
from math import lcm

def is_position(line):
	return ' is at ' in line
def is_offset(line):
	return ' from ' in line
def is_between(line):
	return ' between ' in line

input_file = os.path.join(os.path.dirname(__file__), 'input07.txt')
with open(input_file) as f:
	lines = f.read().splitlines()
	lines.sort(key=lambda x: 0 if is_position(x) else 1 if is_offset(x) else 2)

SHOVEL = 'SHOVEL'

def parse_offset(string):
	return tuple(map(int, string.split(',')))
def vec_neg(x):
	return (-x[0], -x[1])
def vec_add(x, y):
	return (x[0] + y[0], x[1] + y[1])
def vec_sub(x, y):
	return vec_add(x, vec_neg(y))
def vec_mult(x, value):
	return (x[0]*value, x[1]*value)
def vec_div(x, value):
	return (x[0]//value, x[1]//value)
def vec_format(x):
	return f'{x[0]},{x[1]}'

# Find nodes and remap to indices
names = []
ids = {}
def new_node(name):
	if name in ids:
		return
	ids[name] = len(names)
	names.append(name)

for l in lines:
	words = l.split()
	new_node(words[0])
	if is_offset(l):
		new_node(words[4])
	elif is_between(l):
		new_node(words[3])
		new_node(words[5])

# Construct the linear system
assert len(ids) >= len(lines)
matrix = [{} for _ in range(len(ids))]
right_side = [None] * len(ids)

for idx, l in enumerate(lines):
	words = l.split()
	if is_position(l):
		matrix[idx] = {ids[words[0]]: 1}
		right_side[idx] = parse_offset(words[3])
	elif is_offset(l):
		matrix[idx] = {ids[words[0]]: 1, ids[words[4]]: -1}
		right_side[idx] = parse_offset(words[2])
	else:
		assert is_between(l)
		matrix[idx] = {ids[words[0]]: 2, ids[words[3]]: -1, ids[words[5]]: -1}
		right_side[idx] = (0, 0)

# Solve the linear system
def multiply_row(row, mult):
	matrix[row] = {k: v * mult for k, v in matrix[row].items()}
	right_side[row] = vec_mult(right_side[row], mult)
def add_row(row_from, row_to):
	for idx, value in matrix[row_from].items():
		new_val = matrix[row_to].get(idx, 0) + value
		matrix[row_to][idx] = new_val
		if new_val == 0:
			matrix[row_to].pop(idx, None)
	right_side[row_to] = vec_add(right_side[row_to], right_side[row_from])
def get_node(row):
	assert len(matrix[row]) == 1 and row in matrix[row]
	return vec_div(right_side[row], matrix[row][row])

for i in range(len(matrix)):
	if i not in matrix[i]:
		for k in range(i+1, len(matrix)):
			if i in matrix[k]:
				matrix[i], matrix[k] = matrix[k], matrix[i]
				right_side[i], right_side[k] = right_side[k], right_side[i]
				break
	if i not in matrix[i]:
		continue
	for j in range(len(matrix)):
		if j == i: continue
		if i not in matrix[j]: continue
		multiple = lcm(matrix[j][i], matrix[i][i])
		if matrix[i][i] != multiple:
			multiply_row(i, multiple // matrix[i][i])
		if matrix[j][i] != -multiple:
			multiply_row(j, -multiple // matrix[j][i])
		add_row(i, j)
for i in range(len(matrix)-1, -1, -1):
	if i not in matrix[i]:
		for k in range(i-1, -1, -1):
			if i in matrix[k]:
				matrix[i], matrix[k] = matrix[k], matrix[i]
				right_side[i], right_side[k] = right_side[k], right_side[i]
				break
	if i not in matrix[i]:
		continue
	for j in range(len(matrix)-1, -1, -1):
		if i == j: continue
		if i not in matrix[j]: continue
		multiple = lcm(matrix[j][i], matrix[i][i])
		if matrix[i][i] != multiple:
			multiply_row(i, multiple // matrix[i][i])
		if matrix[j][i] != -multiple:
			multiply_row(j, -multiple // matrix[j][i])
		add_row(i, j)

def solve_part1():
	return vec_format(get_node(ids[SHOVEL]))

def solve_part2():
	return vec_format(get_node(ids['X']))

print('Part 1:', solve_part1()) # 17517,15487
print('Part 2:', solve_part2()) # 15699,13150
