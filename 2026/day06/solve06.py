import os

input_file = os.path.join(os.path.dirname(__file__), 'input06.txt')
with open(input_file) as f:
	lines = f.read().splitlines()

def parse_graph():
	graph: dict[int, set] = {}
	for line in lines:
		left, right = line.split('-')
		neighbors = list(map(int, right.split(',')))
		left = int(left)
		for n in neighbors:
			graph.setdefault(left, set())
			graph.setdefault(n, set())
			graph[n].add(left)
			graph[left].add(n)
	return graph

inf = 10**9
graph = parse_graph()
corners = [node for node, next in graph.items() if len(next) == 2]

def visit_nodes(graph: dict[int, set], start_nodes: list[int]):
	dist = [inf] * (max(graph) + 1)

	for _from in start_nodes:
		dist[_from] = 0

	current_nodes = start_nodes
	while len(current_nodes) > 0:
		next_nodes = []
		for _from in current_nodes:
			for _to in graph[_from]:
				if dist[_to] == inf:
					dist[_to] = dist[_from] + 1
					next_nodes.append(_to)
		current_nodes = next_nodes
	return dist

def solve_part1():
	dist = visit_nodes(graph=graph, start_nodes=corners)
	return dist.index(max(filter(lambda x: x!=inf, dist)))

def solve_part2():
	coord = [
		(47, 30),
		(29, 59),
		(56, 35),
	]
	target = 2026
	distances = [visit_nodes(graph=graph, start_nodes=[x]) for x in corners]
	coord_sum = [[d[idx+1] - (x+y) for idx, (x,y) in enumerate(coord)] for d in distances]
	coord_diff = [[d[idx+1] - (x-y) for idx, (x,y) in enumerate(coord)] for d in distances]

	sum_corner_idx = -1
	diff_corner_idx = -1
	for i in range(len(corners)):
		if all([coord_sum[i][j] == coord_sum[i][0] for j in range(len(coord))]):
			sum_corner_idx = i
		if all([coord_diff[i][j] == coord_diff[i][0] for j in range(len(coord))]):
			diff_corner_idx = i

	a1 = distances[sum_corner_idx][target] - coord_sum[sum_corner_idx][0]
	a2 = distances[diff_corner_idx][target] - coord_diff[diff_corner_idx][0]
	x = (a1 + a2) // 2
	y = (a1 - a2) // 2
	return f'{x},{y}'


print('Part 1:', solve_part1()) # 551
print('Part 2:', solve_part2()) # 41,53
