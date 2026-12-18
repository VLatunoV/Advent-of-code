import os

input_file = os.path.join(os.path.dirname(__file__), 'input09.txt')
with open(input_file) as f:
	lines = f.read().splitlines()

UP = 1 << 0
RIGHT = 1 << 1
DOWN = 1 << 2
LEFT = 1 << 3
ALL = LEFT | RIGHT | UP | DOWN
directions = [UP, RIGHT, DOWN, LEFT]

rows = len(lines)
cols = len(lines[0])
board = [[lines[r][c] for c in range(cols)] for r in range(rows)]
required = [[0] * cols for _ in range(rows)]
free = [[ALL] * cols for _ in range(rows)]
pipes = {}

def rotate(x):
	return ((x & 0x7) << 1) | ((x & 0x8) >> 3)
def rotate_twice(x):
	return ((x & 0x3) << 2) | ((x & 0xc) >> 2)
def invert(x):
	return (~x) & 0xf
def has_dir(x, dir):
	return (x & dir) != 0

def lead_count(x):
	res = 0
	while x > 0:
		res += 1
		x = x & (x-1)
	return res

COST = {'|': 2,'-': 3,'F': 5,'7': 7,'L': 11,'J': 13}

def get_leads(tile):
	match tile:
		case '|': return UP | DOWN
		case '-': return LEFT | RIGHT
		case 'F': return RIGHT | DOWN
		case '7': return LEFT | DOWN
		case 'L': return RIGHT | UP
		case 'J': return LEFT | UP
		case '.': return ALL
		case '#': return 0
	raise RuntimeError(f"Invalid tile '{tile}'")

def get_tile(leads):
	if leads == (UP | DOWN): return '|'
	if leads == (LEFT | RIGHT): return '-'
	if leads == (RIGHT | DOWN): return 'F'
	if leads == (LEFT | DOWN): return '7'
	if leads == (RIGHT | UP): return 'L'
	if leads == (LEFT | UP): return 'J'
	if leads == (ALL): return '.'
	if leads == (0): return '#'
	raise RuntimeError(f"Invalid leads '{leads}'")

def get_offset(dir):
	if dir == UP: return (-1, 0)
	if dir == DOWN: return (1, 0)
	if dir == LEFT: return (0, -1)
	if dir == RIGHT: return (0, 1)
	raise RuntimeError(f"Invalid dir '{dir}'")

def update_required(row, col):
	val = required[row][col]
	if (val & UP) and row-1 >= 0:
		required[row-1][col] |= DOWN
	if (val & DOWN) and row+1 < rows:
		required[row+1][col] |= UP
	if (val & LEFT) and col-1 >= 0:
		required[row][col-1] |= RIGHT
	if (val & RIGHT) and col+1 < cols:
		required[row][col+1] |= LEFT

def update_free(row, col):
	val = free[row][col]
	if not (val & UP) and row-1 >= 0:
		free[row-1][col] &= ~DOWN
	if not (val & DOWN) and row+1 < rows:
		free[row+1][col] &= ~UP
	if not (val & LEFT) and col-1 >= 0:
		free[row][col-1] &= ~RIGHT
	if not (val & RIGHT) and col+1 < cols:
		free[row][col+1] &= ~LEFT

def follow_pipe(row, col, direction):
	assert board[row][col] == '.'
	start = (row, col)
	curr = start
	while True:
		off = get_offset(direction)
		curr = (curr[0] + off[0], curr[1] + off[1])

		tile = board[curr[0]][curr[1]]
		if tile == '.':
			break

		direction = required[curr[0]][curr[1]] & invert(rotate_twice(direction))
	return curr

def new_pipe(row, col):
	leads = required[row][col]
	assert (row, col) not in pipes
	assert lead_count(required[row][col]) == 2

	offs = [get_offset(d) for d in directions if has_dir(leads, d)]
	ends = [(row + off[0], col + off[1]) for off in offs]
	assert len(ends) == 2

	assert all(board[e[0]][e[1]] == '.' for e in ends)
	if ends[0] in pipes:
		deduce_tile(*ends[0])
		ends[0] = pipes.pop(ends[0])
	if ends[1] in pipes:
		deduce_tile(*ends[1])
		ends[1] = pipes.pop(ends[1])

	pipes[ends[0]] = ends[1]
	pipes[ends[1]] = ends[0]
	assert all(board[e[0]][e[1]] == '.' for e in ends)

def extend_pipe(row, col):
	assert (row, col) in pipes
	end = pipes.pop((row, col))
	leads = required[row][col]
	for d in [d for d in directions if (leads&d) != 0]:
		off = get_offset(d)
		nrow, ncol = row + off[0], col + off[1]
		if board[nrow][ncol] != '.':
			continue

		if (nrow, ncol) in pipes:
			placed = deduce_tile(nrow, ncol)
			(nrow, ncol) = pipes.pop((nrow, ncol))
			assert placed
		if len(pipes) > 0:
			pipes[(nrow, ncol)] = end
			pipes[end] = (nrow, ncol)
			assert board[nrow][ncol] == '.'
			assert board[end[0]][end[1]] == '.'

def init_tables():
	for r in range(rows):
		free[r][0] &= ~LEFT
		free[r][cols-1] &= ~RIGHT
	for c in range(cols):
		free[0][c] &= ~UP
		free[rows-1][c] &= ~DOWN

	for r in range(rows):
		for c in range(cols):
			tile = board[r][c]
			if tile == '.':
				continue

			leads = get_leads(tile)
			required[r][c] = leads
			update_required(r, c)
			free[r][c] = leads
			update_free(r, c)

def deduce_tile(r, c):
	if board[r][c] != '.':
		return False
	if lead_count(required[r][c]) == 2:
		board[r][c] = get_tile(required[r][c])
		free[r][c] = required[r][c]
		update_free(r, c)
		return True
	elif lead_count(free[r][c]) == 2:
		board[r][c] = get_tile(free[r][c])
		required[r][c] = free[r][c]
		update_required(r, c)
		return True
	return False

def place_tiles():
	has_change = True
	while has_change:
		has_change = False
		for r in range(rows):
			for c in range(cols):
				if deduce_tile(r, c):
					has_change = True
					if len(pipes) == 0:
						continue
					if (r, c) in pipes:
						extend_pipe(r, c)
					else:
						new_pipe(r, c)

def populate_pipes():
	for r in range(rows):
		for c in range(cols):
			if lead_count(required[r][c]) == 1 and (r, c) not in pipes:
				direction = required[r][c]
				end = follow_pipe(r, c, direction)
				pipes[(r, c)] = end
				pipes[end] = (r, c)

def calc_cost():
	ans = 0
	for r in range(rows):
		for c in range(cols):
			ans += COST.get(board[r][c], 0) * (1 + r + c*1000)
	return ans

def solve_part1():
	init_tables()
	place_tiles()
	return calc_cost()

def solve_part2():
	populate_pipes()

	has_change = True
	while has_change:
		has_change = False
		# Add restrictions on pipes. They cannot close on themselves.
		for start, end in pipes.items():
			for d in directions:
				off = get_offset(d)
				npos = (start[0] + off[0], start[1] + off[1])
				if npos == end:
					free[start[0]][start[1]] &= invert(d)
					free[end[0]][end[1]] &= invert(rotate_twice(d))
					has_change = True
					break

		place_tiles()

	unknown_cells = sum(1 for r in range(rows) for c in range(cols) if board[r][c] == '.')

	assert unknown_cells == 0
	return calc_cost()

print('Part 1:', solve_part1()) # 8068587192
print('Part 2:', solve_part2()) # 8723706570
