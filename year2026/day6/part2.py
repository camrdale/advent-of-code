from aoc.input import InputParser
from aoc import log
from aoc.map import Coordinate, Offset
from aoc.runner import Part

from year2026.day6.shared import build_grid


class Part2(Part):
    def run(self, parser: InputParser) -> Coordinate:
        input = parser.get_input()
        coords_1: Coordinate
        coords_2: Coordinate
        coords_3: Coordinate
        light_x : int
        coords_1, coords_2, coords_3, light_x = parser.get_additional_params()

        light_grid = build_grid(input)

        light_coords: dict[int, Coordinate] = {}
        for row, row_lights in enumerate(light_grid):
            for column, light in enumerate(row_lights):
                light_coords[light] = Coordinate(row, column)

        # A direction to translate from light 1. Values will be 1 or -1.
        direction = Offset(0, 0)

        # Determine directions from 1 -> 2
        delta_2_1_mine = light_coords[2].difference(light_coords[1])
        delta_2_1_theirs = coords_2.difference(coords_1)
        if delta_2_1_mine.x != 0:
            direction = direction._replace(x=delta_2_1_mine.x // delta_2_1_theirs.x)
        if delta_2_1_mine.y != 0:
            direction = direction._replace(y=delta_2_1_mine.y // delta_2_1_theirs.y)

        # Determine directions from 1 -> 3
        delta_3_1_mine = light_coords[3].difference(light_coords[1])
        delta_3_1_theirs = coords_3.difference(coords_1)
        if delta_3_1_mine.x != 0:
            if direction.x != 0:
                assert direction.x == delta_3_1_mine.x // delta_3_1_theirs.x, (direction, delta_3_1_mine, delta_3_1_theirs)
            else:
                direction = direction._replace(x=delta_3_1_mine.x // delta_3_1_theirs.x)
        if delta_3_1_mine.y != 0:
            if direction.y != 0:
                assert direction.y == delta_3_1_mine.y // delta_3_1_theirs.y, (direction, delta_3_1_mine, delta_3_1_theirs)
            else:
                direction = direction._replace(y=delta_3_1_mine.y // delta_3_1_theirs.y)

        assert abs(direction.x) == 1 and abs(direction.y) == 1, direction

        x_coords = light_coords[light_x]
        delta_x_1_mine = x_coords.difference(light_coords[1])
        delta_x_1_theirs = Offset(delta_x_1_mine.x * direction.x, delta_x_1_mine.y * direction.y)
        their_x_coords = coords_1.add(delta_x_1_theirs)

        log.log(log.RESULT, f'Light {light_x} is at coordinates: {their_x_coords}')
        return their_x_coords


part = Part2()

part.add_result(Coordinate(12,22), """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""", Coordinate(11,20), Coordinate(10,22), Coordinate(12,20), 7)

part.add_result(Coordinate(46,37), None, Coordinate(47,30), Coordinate(29,59), Coordinate(56,35), 2026)
