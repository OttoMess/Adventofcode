import time


EXAMPLE = "AoC_inputs/2026/day_1_example.txt"
INPUT = "AoC_inputs/2026/day_1.txt"


class Puzzle1:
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
        collector = {}

        for i in self.input:
            if i not in collector:
                collector[i] = 1
            else:
                collector[i] += 1

        lijst = dict(sorted(collector.items(), key=lambda item: item[1], reverse=True))
        answer = 1
        keys_tuple = tuple(lijst.keys())
        for j in range(3):
            answer *= int(keys_tuple[j])

        return answer

    def part2(self)-> int:
        collector = {}

        for i in self.input:
            if i not in collector:
                collector[i] = 1
            else:
                collector[i] += 1

        lijst = dict(sorted(collector.items(), key=lambda item: item[1]))
        answer = 1
        keys_tuple = tuple(lijst.keys())
        for j in range(3):
            answer *= int(keys_tuple[j])

        return answer
        return 0


Puzzle1(EXAMPLE)
Puzzle1(INPUT)
