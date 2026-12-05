import os

input_file = os.path.join(os.path.dirname(__file__), 'input03.txt')
with open(input_file) as f:
	forest = f.read().splitlines()

cols = len(forest[0])
rows = len(forest)
start_positions = [(row, col) for row in range(rows) for col in range(cols) if forest[row][col] == '#']

def valid_row(row):
	return row >= 0 and row < rows
def valid_col(col):
	return col >= 0 and col < cols
def valid_corner(corner):
	row, col = corner
	return valid_row(row) and valid_col(col)

def check_square(row, col, size, rotation):
	assert 0 <= rotation and rotation <= size
	if forest[row][col] != '#':
		return False

	row_end = row + size - 1
	col_end = col + size - 1
	right_corner = (row + rotation, col_end - rotation)
	bottom_corner = (row_end - rotation, col - rotation)
	diag_corner = (row_end, col_end - 2*rotation)

	return \
		valid_corner(right_corner)  and forest[right_corner[0]][right_corner[1]] == '#' and \
		valid_corner(bottom_corner) and forest[bottom_corner[0]][bottom_corner[1]] == '#' and \
		valid_corner(diag_corner)   and forest[diag_corner[0]][diag_corner[1]] == '#'

def solve_part1():
	ans = 0
	max_size = max(cols, rows)
	for size in range(2, max_size+1):
		for row_start in range(rows-size+1):
			for col_start in range(cols-size+1):
				ans += check_square(row_start, col_start, size, 0)
	return ans

def solve_part2():
	ans = 0
	max_size = max(rows, cols)
	for row_start, col_start in start_positions:
		for size in range(2, max_size+1):
			for rotation in range(size-1):
				ans += check_square(row_start, col_start, size, rotation)
	return ans

print('Part 1:', solve_part1()) # 345
print('Part 2:', solve_part2()) # 1525
