import time


EXAMPLE = "AoC_inputs/2026/day_2_example.txt"
INPUT = "AoC_inputs/2026/day_2.txt"


class Puzzle2:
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
                for char in line.strip():
                    data.append(char)
        self.input = data

    def part1(self)-> int:
        base = ['r','o','y','g','b','v']
        index =0
        count_steps = 0
        for target in self.input:
            if target == base[index]:
                count_steps += 6
            else:
                while target != base[index]:
                    count_steps +=1 
                    index +=1
                    index = index %6 
        return count_steps

    def part2(self)-> int:
        return 0


# Puzzle2(EXAMPLE)
Puzzle2(INPUT)
