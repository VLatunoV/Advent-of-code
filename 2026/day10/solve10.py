import os

input_file = os.path.join(os.path.dirname(__file__), 'input10.txt')
with open(input_file) as f:
	lines = f.read().splitlines()

MOVES = [(0, 1), (1, 0), (0, -1), (-1, 0)]

regions = []
start_idx = 0
for idx in range(len(lines)):
	if len(lines[idx]) == 0:
		regions.append(lines[start_idx:idx])
		start_idx = idx + 1
regions.append(lines[start_idx:])

def bfs_region(region, row, col):
	rows = len(region)
	cols = len(region[0])
	visited = [[False] * cols for _ in range(rows)]
	visited[row][col] = True
	curr_front = [(row, col)]
	dist = 0
	while len(curr_front) > 0:
		dist += 1
		next_front = []
		for r, c in curr_front:
			for off in MOVES:
				nr = r + off[0]
				nc = c + off[1]
				if region[nr][nc] == 'S':
					return dist
				if region[nr][nc] != '#' and not visited[nr][nc]:
					visited[nr][nc] = True
					next_front.append((nr, nc))
		curr_front = next_front
	raise RuntimeError(f"Impossible exit from {col}, {row}")

def solver_part1(region):
	result = 0
	for row in range(len(region)):
		line = region[row]
		for col in range(len(line)):
			if line[col] == '@':
				result += bfs_region(region, row, col)
	return result

def solve(region_solver):
	ans = 1
	for r in regions:
		result = region_solver(r)
		ans *= result
	return ans

print('Part 1:', solve(solver_part1)) # 53528903680
print('Part 2:', None)
