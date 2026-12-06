from functools import partial
import os

input_file = os.path.join(os.path.dirname(__file__), 'input05.txt')
with open(input_file) as f:
	lines = f.read().splitlines()

def appnd(x, digit):
	return x*10 + digit

def mult(x, value):
	return x * value

def div(x, value):
	return x // value

def replace(x, a, b):
	res = 0
	digit_pos = 1
	while True:
		digit = x % 10
		if digit == a:
			digit = b
		res += digit_pos * digit
		digit_pos *= 10
		x //= 10
		if x == 0:
			break
	return res

def to_oct(x):
	res = 0
	digit_pos = 1
	while x > 0:
		res += digit_pos * (x % 8)
		digit_pos *= 10
		x //= 8
	return res

def backspace(x):
	return x // 10

def parse_buttons():
	def parse_button(label: str):
		if label == 'oct':
			return to_oct
		if label == 'bksp':
			return backspace
		if label.find('->') != -1:
			a, b = label.split('->')
			return partial(replace, a=int(a), b=int(b))
		if label[0] == '*':
			return partial(mult, value=int(label[1:]))
		if label[0] == '/':
			return partial(div, value=int(label[1:]))
		return partial(appnd, digit=int(label))

	buttons = lines[0].split()
	return [parse_button(button[1:-1]) for button in buttons]

buttons = parse_buttons()

def solve(part):
	reachable = {0}
	unvisited = reachable
	for _ in range(3 if part==1 else 10**18):
		new_reachable = set()
		for x in unvisited:
			for button in buttons:
				new = button(x)
				if new <= 9999:
					new_reachable.add(new)
		unvisited = new_reachable.difference(reachable)
		reachable.update(unvisited)
		if len(unvisited) == 0:
			break
	return sum(reachable)

print('Part 1:', solve(part=1)) # 18787
print('Part 2:', solve(part=2)) # 41068008
