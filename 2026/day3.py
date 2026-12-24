import itertools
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
            # after first tree i need to find all sets of tree form that tree in the row then move to next tree
            # output could be list of set of tree within that row
            temp = [] # used as left top tree
            for i, plot  in enumerate(row):
                if plot == '#': 
                    # tree found
                    temp.append(i)
            if len(temp) <2:
                to_check.append([])
            else:
                tree_sets = list(itertools.combinations(temp, 2))
                to_check.append(tree_sets)

        # to_check is list of all tree pairs in the same row. Next step is to find spacing and see if on corrert
        # row the same tree pair excist. 

        tree_squares = 0
        for i, row in enumerate(to_check):
            for tree_pair in row:
                spacing = tree_pair[1] - tree_pair[0]
                bottom_row = i+spacing
                if bottom_row >= len(to_check): # assure not looking out of the range
                    continue
                elif tree_pair in to_check[bottom_row]:
                    tree_squares += 1

        return tree_squares

    def part2(self)-> int:

    #  alter the way of solving or try to rotate the field. 
    #  there is a center point in the data
    #  how to prevent counting the same tree squares
        return 0


Puzzle3(EXAMPLE)
Puzzle3(INPUT)
