from aoc.input import InputParser
from aoc import log
from aoc.runner import Part

from year2026.day6.shared import build_grid


class Part1(Part):
    def run(self, parser: InputParser) -> int:
        input = parser.get_input()

        light_grid = build_grid(input)

        center_light = light_grid[len(light_grid) // 2][len(light_grid) // 2]

        log.log(log.RESULT, f'The number at the center of the grid: {center_light}')
        return center_light


part = Part1()

part.add_result(6, """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""")

part.add_result(1360)
