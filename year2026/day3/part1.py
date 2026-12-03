import itertools

from aoc.input import InputParser
from aoc import log
from aoc.runner import Part


class Part1(Part):
    def run(self, parser: InputParser) -> int:
        input = parser.get_input()

        forest_pairs: list[set[tuple[int, int]]] = []
        for line in input:
            indexes = [i for i, char in enumerate(line) if char == '#']
            forest_pairs.append(set(itertools.combinations(indexes, 2)))

        num_squares = 0
        for row, row_pairs in enumerate(forest_pairs):
            for left, right in row_pairs:
                width = right - left
                if row + width < len(forest_pairs) and (left, right) in forest_pairs[row+width]:
                    num_squares += 1

        log.log(log.RESULT, f'The number of squares in the forest: {num_squares}')
        return num_squares


part = Part1()

part.add_result(1, """
#...#
.....
.....
.....
#...#
""")

part.add_result(1, """
.#..#
.....
.....
.#..#
.....
""")

part.add_result(1, """
.....
.....
.##..
.##..
.....
""")

part.add_result(1, """
#.###
.##.#
##.##
.#.#.
.##.#
""")

part.add_result(2, """
#..#
.##.
.##.
#..#
""")

part.add_result(2, """
#...#
.....
..#.#
.....
#.#.#
""")

part.add_result(2, """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
""")

part.add_result(2, """
.##..
.##.#
.....
#.##.
..##.
""")

part.add_result(5, """
#.#.#
.....
#.#.#
.....
#.#.#
""")

part.add_result(30, """
#####
#####
#####
#####
#####
""")

part.add_result(382)
