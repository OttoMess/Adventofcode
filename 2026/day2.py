import time


EXAMPLE = "AoC_inputs/2026/day_2_example.txt"
INPUT = "AoC_inputs/2026/day_2.txt"


class Puzzle2:
    def __init__(self, path) -> None:
        start_time = time.time()

        self.file_path = path
        self.input = list()

        print(self.file_path)
        self.base=['r','o','y','g','b','v']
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
        index =0
        count_steps = 0
        for target in self.input:
            if target == self.base[index]:
                count_steps += 6
            else:
                while target != self.base[index]:
                    count_steps += 1 
                    index +=1
                    index = index % 6 
        return count_steps

    def part2(self)-> int:
        options_dict = dict()
        for i in self.input:
            if i not in options_dict:
                options_dict[i] = 1
            else:
                options_dict[i] += 1
        options = list(options_dict.keys())
        steps = 0


        current = 'r'

        option_left = True
        while option_left:
            # if option sis is dict by 0 count, no steps are added and will be removed
            location = self.base.index(current)
            prio_list = [(self.base[(location -i) %6],6-i) for i in range(6)]

            #repeat to same color
            if prio_list[0][0] in options :
                # moving to same color which is 6 steps
                # checking the number of times 
                amount = options_dict[current]
                steps += 6 * amount

                # remove option for dict and list
                options_dict.pop(current)
                options = list(options_dict.keys())

            # move to new collor 
            for i in prio_list:
                check = i
                if check[0] in options:
                        current = check[0]
                        steps += check[1]
                        options_dict[check[0]] -=1
                        break
                else:
                    continue

            if len(options) ==0:
                option_left = False
            
        return steps


Puzzle2(EXAMPLE)
Puzzle2(INPUT)
