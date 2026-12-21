import os

input_file = os.path.join(os.path.dirname(__file__), 'input12.txt')
with open(input_file) as f:
	recursive_grid = {}
	flat_grid = {}
	for t in f.read().strip().split('\n\n\n'):
		name, recursive, flat = t.split('\n\n')
		id = name[6]
		recursive_grid[id] = recursive.split('\n')
		flat_grid[id] = flat.split('\n')

START = 'T'
ROWS = len(flat_grid[START])
COLS = len(flat_grid[START][0])

UP, RIGHT, DOWN, LEFT = tuple(range(4))
OFFSET_IDX = {
	(-1, 0): UP,
	(0, 1): RIGHT,
	(1, 0): DOWN,
	(0, -1): LEFT,
}
DIRECTIONS = [UP, RIGHT, DOWN, LEFT]
OFFSETS = [None] * len(OFFSET_IDX)
for off, idx in OFFSET_IDX.items():
	OFFSETS[idx] = off

def rotate_twice(x):
	return (x+2)%4

def init_cost_bfs(grid):
	result = [[None] * len(OFFSETS) for _ in range(len(OFFSETS))]
	for dir_from, idx_from in OFFSET_IDX.items():
		start = ((dir_from[0]+1)*(ROWS//2), (dir_from[1]+1)*(COLS//2))
		result[idx_from][idx_from] = 0

		visited = [[False] * COLS for _ in range(ROWS)]
		visited[start[0]][start[1]] = True
		front = [start]
		dist = 0

		while len(front) > 0:
			dist += 1
			next_front = []
			for curr in front:
				for from_off in OFFSETS:
					nrow = curr[0] + from_off[0]
					ncol = curr[1] + from_off[1]
					if nrow < 0 or nrow >= ROWS or ncol < 0 or ncol >= COLS or grid[nrow][ncol] == '#' or visited[nrow][ncol]:
						continue
					visited[nrow][ncol] = True
					next_front.append((nrow, ncol))
					if nrow == 0 or nrow == ROWS-1 or ncol == 0 or ncol == COLS-1:
						offset = ((nrow*2)//(ROWS-1) - 1, (ncol*2)//(COLS-1) - 1)
						result[idx_from][OFFSET_IDX[offset]] = dist
			front = next_front
	return result

def dijkstra(grid, cost):
	import heapq

	result = [[None] * len(OFFSETS) for _ in range(len(OFFSETS))]
	for off, idx in OFFSET_IDX.items():
		start = ((off[0]+1)*(ROWS//2), (off[1]+1)*(COLS//2))
		result[idx][idx] = 0

		# Use staggered grids centered on the cell edges
		# Two grids for horizontal and vertical nodes
		visited = [[[0]*4 for _ in range(COLS)] for _ in range(ROWS)]
		dist = [[[None]*4 for _ in range(COLS)] for _ in range(ROWS)]
		dist[start[0]][start[1]][idx] = 0

		q = []
		heapq.heappush(q, (0, start, idx))
		while len(q) > 0:
			curr_dist, (row, col), dir = heapq.heappop(q)
			if visited[row][col][dir]:
				continue
			visited[row][col][dir] = 1
			tile = grid[row][col]

			if (row == 0 and dir == UP) or \
				(row == ROWS-1 and dir == DOWN) or \
				(col == 0 and dir == LEFT) or \
				(col == COLS-1 and dir == RIGHT):
				result[idx][dir] = curr_dist
				if all(x is not None for x in result[idx]):
					break

			for off, next_dir in OFFSET_IDX.items():
				if dir != next_dir:
					c = cost[tile][dir][next_dir]
					nrow, ncol = row, col
					if c is None:
						continue
				else:
					c = 1
					next_dir = rotate_twice(dir)
					nrow = row + off[0]
					ncol = col + off[1]

				if nrow < 0 or nrow >= ROWS or ncol < 0 or ncol >= COLS:
					continue
				if dist[nrow][ncol][next_dir] is None or dist[nrow][ncol][next_dir] > (curr_dist + c):
					ndist = curr_dist + c
					dist[nrow][ncol][next_dir] = ndist
					heapq.heappush(q, (ndist, (nrow, ncol), next_dir))
	return result

def solve_part1():
	# Initial costs
	costs = {name: init_cost_bfs(grid) for name, grid in flat_grid.items()}

	max_iterations = 8
	for _ in range(1 + max_iterations):
		new_costs = {name: dijkstra(recursive_grid[name], costs) for name in costs.keys()}
		costs = new_costs

	return costs[START][LEFT][RIGHT]

print('Part 1:', solve_part1()) # 905961868637174
