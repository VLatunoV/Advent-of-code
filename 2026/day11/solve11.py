import os

input_file = os.path.join(os.path.dirname(__file__), 'input11.txt')
with open(input_file) as f:
	lines = f.read().splitlines()

ACC = 'acc'
PLUS = '+'
MINUS = '-'
LT = '<'
GT = '>'

def get_value(x, acc):
	return acc if x == ACC else int(x)

def solve_part1():
	ans = 2026
	for l in lines:
		words = l.split()
		_, _, left, op, right, *others = words
		left = get_value(left, ans)
		right = get_value(right, ans)
		new_value = left + right if op == PLUS else left - right
		if len(others) > 0:
			assert len(others) == 4
			_, left, op, right = others
			assert left == ACC
			right = int(right)
			if (op == LT and ans < right) or (op == GT and ans > right):
				ans = new_value
		else:
			ans = new_value
	return ans

def intersect_interval(interval, pred, limit):
	''' Split the interval by the limit value and return two intervals:
		 - 1st one is included by the predicate
		 - 2nd one is NOT included by the predicate
		Either can be None
	'''
	l, r = interval
	l_in = pred(l)
	r_in = pred(r)
	if l_in and r_in:
		return interval, None
	if l_in:
		return (l, limit-1), (limit, r)
	if r_in:
		return (limit+1, r), (l, limit)
	return None, interval

def merge_intervals(intervals):
	intervals.sort()
	result = []
	idx = 0
	while idx < len(intervals):
		next_interval = intervals[idx]
		idx += 1
		while idx < len(intervals):
			if intervals[idx][0] <= next_interval[1] + 1:
				next_interval = (min(next_interval[0], intervals[idx][0]), max(next_interval[1], intervals[idx][1]))
				idx +=1
			else:
				break
		result.append(next_interval)

	return result

def solve_part2():
	ans = [(2026, 2026)]
	for l in reversed(lines):
		words = l.split()
		_, _, left, op, right, *others = words
		if len(others) == 0:
			if op == PLUS:
				assert left == ACC
				right = int(right)
				ans = list(map(lambda x: (x[0] - right, x[1] - right), ans))
			else:
				assert right == ACC
				left = int(left)
				ans = list(map(lambda x: (left - x[1], left - x[0]), ans))
		else:
			assert len(others) == 4
			_, if_left, if_op, if_right = others
			assert if_left == ACC
			if_right = int(if_right)
			pred = lambda x: (if_op == LT and x < if_right) or (if_op == GT and x > if_right)

			new_ans = []
			for inter in ans:
				_, excluded = intersect_interval(inter, pred, if_right)
				if excluded is not None:
					new_ans.append(excluded)

				if op == PLUS:
					assert left == ACC
					right = int(right)
					included, _ = intersect_interval((inter[0] - right, inter[1] - right), pred, if_right)
					if included is not None:
						new_ans.append(included)
				else:
					assert right == ACC
					left = int(left)
					included, _ = intersect_interval((left - inter[1], left - inter[0]), pred, if_right)
					if included is not None:
						new_ans.append(included)
			ans = new_ans
		ans = merge_intervals(ans)
	return sum(x[1]-x[0]+1 for x in ans)


print('Part 1:', solve_part1()) # 7647170
print('Part 2:', solve_part2()) # 210288458120528
