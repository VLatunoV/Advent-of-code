import os

input_file = os.path.join(os.path.dirname(__file__), 'input10.txt')
with open(input_file) as f:
	lines = f.read().splitlines()

MOVES = [(0, 1), (1, 0), (0, -1), (-1, 0)]

class MinPriorityQueue:
	def __init__(self):
		self.data = [None]

	def __repr__(self):
		return f"{self.data}"

	def push(self, elem):
		self.data.append(elem)
		self.__bubble_up(len(self.data) - 1)

	def pop_min(self):
		assert len(self.data) > 1
		result, self.data[1] = self.data[1], self.data[-1]
		self.data.pop()
		if len(self.data) > 1:
			self.__bubble_down(1)
		return result

	def empty(self):
		assert len(self.data) >= 1
		return len(self.data) <= 1

	def __bubble_down(self, idx):
		assert idx > 0
		while (idx << 1) < len(self.data):
			min_idx, other = idx, (idx << 1)
			if self.data[other] < self.data[min_idx]:
				min_idx = other
			if other+1 < len(self.data) and self.data[other + 1] < self.data[min_idx]:
				min_idx = other + 1

			if min_idx != idx:
				self.data[idx], self.data[min_idx] = self.data[min_idx], self.data[idx]
				idx = min_idx
			else:
				break

	def __bubble_up(self, idx):
		assert idx > 0
		while idx != 1:
			if not (self.data[idx] < self.data[idx >> 1]):
				break
			self.data[idx], self.data[idx >> 1] = self.data[idx >> 1], self.data[idx]
			idx = idx >> 1

def split_regions():
	regions = []
	start_idx = 0
	for idx in range(len(lines)):
		if len(lines[idx]) == 0:
			regions.append(lines[start_idx:idx])
			start_idx = idx + 1
	regions.append(lines[start_idx:])
	return regions

def make_move(region, pos, offset):
	nr = pos[0] + offset[0]
	nc = pos[1] + offset[1]
	return (nr, nc) if region[nr][nc] != '#' else pos

def make_heuristic(region):
	rows = len(region)
	cols = len(region[0])
	ends = find_cells(region, 'S')
	heuristic = [[None] * cols for _ in range(rows)]

	for end in ends:
		dist = 0
		curr_front = [end]
		heuristic[end[0]][end[1]] = dist

		while len(curr_front) > 0:
			dist += 1
			next_front = []
			for pos in curr_front:
				for offset in MOVES:
					nr, nc = make_move(region, pos, offset)
					if heuristic[nr][nc] is None:
						heuristic[nr][nc] = dist
						next_front.append((nr, nc))
			curr_front = next_front

	return heuristic

def a_star(region, starting):
	starting = tuple(starting)
	heuristic = make_heuristic(region)
	visited = set()
	distance = {starting: 0}
	q = MinPriorityQueue()
	q.push((0, starting))

	while not q.empty():
		_, state = q.pop_min()
		d = distance[state]
		if all(region[r][c] == 'S' for r, c in state):
			return d
		visited.add(state)
		for offset in MOVES:
			next_state = tuple(make_move(region, pos, offset) for pos in state)
			next_dist = d + 1
			if (not next_state in distance) or (next_dist < distance[next_state]):
				distance[next_state] = next_dist
				# Max moves is the correct heuristic. For equal costs, prefer the one with least moves (second heuristic)
				# Reduces time by ~30%
				cost = (
					next_dist + max(heuristic[pos[0]][pos[1]] for pos in next_state),
					next_dist + sum(heuristic[pos[0]][pos[1]] for pos in next_state),
				)
				q.push((cost, next_state))

	raise RuntimeError(f"Impossible exit")

def find_cells(region, target):
	starts = []
	for row in range(len(region)):
		line = region[row]
		for col in range(len(line)):
			if line[col] == target:
				starts.append((row, col))
	return starts

def part_1(region):
	starts = find_cells(region, '@')
	return sum(a_star(region, [s]) for s in starts)

def part_2(region):
	starts = find_cells(region, '@')
	return a_star(region, starts)

def solve(region_solver):
	ans = 1
	for r in split_regions():
		result = region_solver(r)
		ans *= result
	return ans

from time import perf_counter_ns
s = perf_counter_ns()
p1 = solve(part_1)
time1 = perf_counter_ns() - s
print(f'[{time1*1e-9:.3f} s] Part 1:', p1) # 53528903680

s = perf_counter_ns()
p2 = solve(part_2)
time2 = perf_counter_ns() - s
print(f'[{time2*1e-9:.3f} s] Part 2:', p2) # 1182799800
