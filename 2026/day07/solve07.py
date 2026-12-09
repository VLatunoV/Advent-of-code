import os

input_file = os.path.join(os.path.dirname(__file__), 'input07.txt')
with open(input_file) as f:
	lines = f.read().splitlines()
	lines.sort()

SHOVEL = 'SHOVEL'

def is_location(instruction):
	return len(instruction) == 2
def is_offset(instruction):
	return len(instruction) == 3
def is_between(instruction):
	return len(instruction) == 4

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

def parse_instruction(line):
	words = line.split()
	node = words[0]
	if 'is at' in line:
		x, y = map(int, words[-1].split(','))
		return (node, (x, y))
	if 'from' in line:
		x, y = map(int, words[2].split(','))
		_from = words[4]
		return (node, (x, y), _from)
	if 'between' in line:
		left, right = words[3], words[5]
		return (node, left, right, None)
	raise RuntimeError("Invalid instruction")

class Graph:
	def __init__(self):
		self.graph = {}
		self.mappings = {}

	def add_node(self, node, position):
		node = self.get_node(node)
		assert node not in self.graph
		self.graph[node] = position

	def add_alias(self, node, alias):
		x = self.get_node(node)
		y = self.get_node(alias)
		if x == y:
			return False
		self.mappings[y] = x
		return True

	def has_node(self, node):
		return self.get_node(node) in self.graph

	def get_node(self, node):
		curr = node
		while node in self.mappings:
			node = self.mappings[node]
		while curr != node:
			tmp = self.mappings[curr]
			self.mappings[curr] = node
			curr = tmp
		return node

	def __getitem__(self, node):
		node = self.get_node(node)
		assert node in self.graph
		return self.graph[node]

	def resolve_alias(self, alias):
		root = self.get_node(alias)
		for node, pos in self.graph.items():
			if self.get_node(node) == root:
				return pos
		raise KeyError("Nema bace")

def find_aliases(graph: Graph, instructions):
	has_change = True
	while has_change:
		has_change = False
		same_between = {}
		same_offset = {}
		for inst in instructions:
			if is_between(inst):
				node, left, right, _ = map(graph.get_node, inst)
				key = tuple(sorted((left, right)))
				same_between.setdefault(key, [])
				same_between[key].append(node)
			elif is_offset(inst):
				node, offset, to = map(graph.get_node, inst)
				same_offset.setdefault(node, [])
				same_offset.setdefault(to, [])
				same_offset[node].append((offset, to))
				same_offset[to].append((vec_neg(offset), node))
		for sneaky in same_between.values():
			for point in sneaky[1:]:
				if graph.add_alias(sneaky[0], point):
					has_change = True
		for sneaky in same_offset.values():
			if len(sneaky) < 2:
				continue
			ssneaky = sorted(sneaky)
			for idx in range(1, len(ssneaky)):
				if ssneaky[idx][0] == ssneaky[idx-1][0]:
					if graph.add_alias(ssneaky[idx][1], ssneaky[idx-1][1]):
						has_change = True

def parse_graph():
	graph = Graph()
	instructions = [parse_instruction(l) for l in lines]
	find_aliases(graph, instructions)

	for inst in instructions:
		if is_location(inst):
			graph.add_node(inst[0], inst[1])
	instructions = list(filter(lambda x: not is_location(x), instructions))

	while True:
		unresolved = []
		for inst in instructions:
			if is_offset(inst):
				node, offset, _from = inst
				if not graph.has_node(node) and not graph.has_node(_from):
					unresolved.append(inst)
					continue
				elif not graph.has_node(node):
					graph.add_node(node, vec_add(graph[_from], offset))
				elif not graph.has_node(_from):
					graph.add_node(_from, vec_sub(graph[node], offset))
			else:
				assert is_between(inst)
				node, left, right, _ = inst
				unknown = [not graph.has_node(n) for n in [node, left, right]]
				if sum(unknown) > 1:
					unresolved.append(inst)
					continue
				elif sum(unknown) == 1:
					if not graph.has_node(node):
						graph.add_node(node, vec_div(vec_add(graph[left], graph[right]), 2))
					elif not graph.has_node(left):
						graph.add_node(left, vec_sub(vec_mult(graph[node], 2), graph[right]))
					else:
						assert not graph.has_node(right)
						graph.add_node(right, vec_sub(vec_mult(graph[node], 2), graph[left]))
		if len(unresolved) == len(instructions):
			break
		instructions = unresolved

	return graph

graph = parse_graph()

def solve_part1():
	return vec_format(graph[SHOVEL])

def solve_part2():
	return vec_format(graph.resolve_alias('X'))

print('Part 1:', solve_part1()) # 17517,15487
print('Part 2:', solve_part2())
