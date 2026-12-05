import os
import argparse

def parse_arguments():
	parser = argparse.ArgumentParser(
		description = "Create a directory structure with python starter files for each day of the advent calendar."
	)
	parser.add_argument("root", help="Name of the root directory.")
	parser.add_argument(
		"-f", "--force",
		help="Force create. Overrides previous files.",
		required=False,
		action='store_true',
	)
	parser.add_argument(
		"-n", "--count",
		help="Days to create",
		default=25,
		type=int,
	)
	return parser.parse_args()

class TemplateCreator:
	def __init__(self, root: str):
		self.root = root

	def create_days(self, *, days: int, force: bool):
		root_created = self.__create_dir_if_missing(self.root)
		days_created = [self.__create_day(day=i+1, force=force) for i in range(days)]

		if root_created:
			print(f"Created folder \"{self.root}\".")
		if any(days_created):
			print(f"Created {sum(days_created)} new days.")
		else:
			print("Nothing new created.")

	def __create_dir_if_missing(self, dir_name: str):
		if not os.path.exists(dir_name):
			os.mkdir(dir_name)
			return True
		return False

	def __create_day(self, day: int, force: bool):
		day_folder_path = self.__get_day_folder_path(day)

		created = self.__create_dir_if_missing(day_folder_path)
		if created or force:
			self.__populate_day(day)
			created = True

		return created

	def __populate_day(self, day: int):
		day_folder_path = self.__get_day_folder_path(day)

		# Create the input file
		input_file_name = self.__get_input_file_name(day)
		with open(f'{os.path.join(day_folder_path, input_file_name)}', 'w'):
			pass

		# Create a python script with boilerplate code for the solution
		solution_file_name = self.__get_solution_file_name(day)
		with open(f'{os.path.join(day_folder_path, solution_file_name)}', 'w') as f:
			f.write('import os\n\n')
			f.write(f"input_file = os.path.join(os.path.dirname(__file__), '{input_file_name}')\n")
			f.write(f"with open(input_file) as f:\n")
			f.write(f"\tlines = f.read().splitlines()\n\n")
			f.write('def solve_part1():\n')
			f.write('\tpass\n\n')
			f.write('def solve_part2():\n')
			f.write('\tpass\n\n')
			f.write("print('Part 1:', solve_part1())\n")
			f.write("print('Part 2:', solve_part2())\n")

	@staticmethod
	def __format_day(day: int):
		return f'{day:02d}'
	@staticmethod
	def __get_day_folder_name(day: int):
		return f'day{TemplateCreator.__format_day(day)}'
	@staticmethod
	def __get_input_file_name(day: int):
		return f'input{TemplateCreator.__format_day(day)}.txt'
	@staticmethod
	def __get_solution_file_name(day: int):
		return f'solve{TemplateCreator.__format_day(day)}.py'

	def __get_day_folder_path(self, day: int):
		return os.path.join(self.root, self.__get_day_folder_name(day))

if __name__ == '__main__':
	args = parse_arguments()
	creator = TemplateCreator(args.root)
	creator.create_days(days=args.count, force=args.force)
