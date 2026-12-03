from aoc.input import InputParser
from aoc import log
from aoc.map import ParsedMap, Offset
from aoc.runner import Part


class Part2(Part):
    def run(self, parser: InputParser) -> int:
        input = parser.get_input()

        forest_map = ParsedMap(input, "#")
        all_trees = forest_map.features['#']

        num_squares = 0
        for start in all_trees:
            for opposite_corner in all_trees:
                # Only consider squares where the opposite corner is to the right and below (or equal).
                if opposite_corner.x <= start.x or opposite_corner.y < start.y:
                    continue
                distance = opposite_corner.difference(start)
                # Other corners have to be on integer coordinates.
                if (distance.x + distance.y) % 2 != 0:
                    continue

                # The two deltas to add/subtract to get the other corners.
                avg = (distance.x + distance.y) // 2
                rem = max(distance.x, distance.y) - avg

                if distance.x > distance.y:
                    # If opposite is more to the right than below, top right corner will be above start.
                    other_corners = (Offset(+avg, -rem), Offset(+rem, +avg))
                else:
                    # If opposite is more below than to the right, top right corner is below start.
                    other_corners = (Offset(+avg, +rem), Offset(-rem, +avg))

                # Check if the other corners exist in the forest.
                if start.add(other_corners[0]) in all_trees and start.add(other_corners[1]) in all_trees:
                    num_squares += 1

        log.log(log.RESULT, f'The number of squares in the forest: {num_squares}')
        return num_squares


part = Part2()

part.add_result(1, """
#...#
.....
.....
.....
#...#
""")

part.add_result(1, """
.#...
....#
.....
#....
...#.
""")

part.add_result(1, """
..#..
.....
#...#
.....
..#..
""")

part.add_result(1, """
....#..
.......
#......
.......
......#
.......
..#....
""")

part.add_result(6, """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""")

part.add_result(6, """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
""")

part.add_result(5, """
#.###
.##.#
##.##
.#.#.
.##.#
""")

part.add_result(196, """
#######
#######
#######
#######
#######
#######
#######
""")

part.add_result(1865)
