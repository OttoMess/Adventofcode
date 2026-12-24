import time


EXAMPLE = "AoC_inputs/2026/day_3_example.txt"
INPUT = "AoC_inputs/2026/day_3.txt"


class Puzzle3:
    def __init__(self, path) -> None:
        start_time = time.time()

        self.file_path = path
        self.input = list()

        print(self.file_path)
        self.read_txt()

        print(f"output part one: {self.part1()}")
        print(f"output part two: {self.part2()}")
        print(f"Run time {round(time.time() - start_time, 4)} [sec]\n")

    def read_txt(self) -> None:
        data = list()
        with open(self.file_path) as file:
            for line in file:
                data.append(line.strip())
        self.input = data

    def part1(self)-> int:

        to_check = []
        for row in self.input:
            temp = []
            for i, plot  in enumerate(row):
                # after first tree i need to find all sets of tree form that tree in the row then move to next tree
                if plot == '#': 
                    # tree found
                    temp.append(i)
        return 0

    def part2(self)-> int:
        return 0


Puzzle3(EXAMPLE)
Puzzle3(INPUT)
