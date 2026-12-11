import math
import os

input_file = os.path.join(os.path.dirname(__file__), 'input08.txt')
with open(input_file) as f:
	lines = f.read().splitlines()

seed = lines[0].split()[1]
pass_start = -1 + int(lines[1].split()[2])
pass_len = int(lines[2].split()[2])

def idx(n):
	l = len(seed)
	if n < l:
		return n
	k = 1 + math.floor((-3 + math.sqrt(1 + 8*(n - l))) / 2)
	g = lambda x: (x*(x+1)) // 2
	while n >= l:
		n = g(k+1) + k - 1 - (n - l)
		assert n >= 0
		if n >= l:
			while g(k) > (n - l):
				k -= 1
	return n

def solve_fast(pass_start, pass_len):
	return ''.join(seed[idx(x)] for x in range(pass_start, pass_start+pass_len))

def solve_part1():
	return solve_fast(pass_start, pass_len)

def solve_part2():
	long_start = pass_start + 100000000000000
	return solve_fast(long_start, pass_len)

print('Part 1:', solve_part1()) # shjgrcqwhjqcshqc
print('Part 2:', solve_part2()) # csjhwqgrccjgrcsh
