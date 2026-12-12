from aoc.input import InputParser
from aoc import log
from aoc.linalg import gauss_jordan
from aoc.map import Coordinate
from aoc.runner import Part

import numpy
import numpy.typing

from year2026.day7.shared import parse_input


def build_matrices(input: list[str]) -> tuple[
        dict[str, int],
        numpy.typing.NDArray[numpy.float64],
        numpy.typing.NDArray[numpy.float64],
        numpy.typing.NDArray[numpy.float64],
        numpy.typing.NDArray[numpy.float64]]:
    known, offsets, betweens = parse_input(input)
    all_locations: dict[str, int] = {}
    num_var = 0
    for location in known:
        if location not in all_locations:
            all_locations[location] = num_var
            num_var += 1

    for location, _, relative_location in offsets:
        if location not in all_locations:
            all_locations[location] = num_var
            num_var += 1
        if relative_location not in all_locations:
            all_locations[relative_location] = num_var
            num_var += 1

    for location, between1, between2 in betweens:
        if location not in all_locations:
            all_locations[location] = num_var
            num_var += 1
        if between1 not in all_locations:
            all_locations[between1] = num_var
            num_var += 1
        if between2 not in all_locations:
            all_locations[between2] = num_var
            num_var += 1

    num_eqs = len(known) + len(betweens) + len(offsets)

    Ax = numpy.zeros((num_eqs, num_var))
    bx = numpy.zeros((num_eqs, ))
    Ay = numpy.zeros((num_eqs, num_var))
    by = numpy.zeros((num_eqs, ))

    eq_num = 0
    for location, coord in known.items():
        i = all_locations[location]
        Ax[eq_num, i] = 1
        Ay[eq_num, i] = 1
        bx[eq_num] = coord.x
        by[eq_num] = coord.y
        eq_num += 1
    for location, offset, relative_location in offsets:
        i = all_locations[location]
        j = all_locations[relative_location]
        Ax[eq_num, j] = -1
        Ay[eq_num, j] = -1
        Ax[eq_num, i] = 1
        Ay[eq_num, i] = 1
        bx[eq_num] = offset.x
        by[eq_num] = offset.y
        eq_num += 1
    for location, between1, between2 in betweens:
        i = all_locations[location]
        j = all_locations[between1]
        k = all_locations[between2]
        Ax[eq_num, j] = 1
        Ay[eq_num, j] = 1
        Ax[eq_num, k] = 1
        Ay[eq_num, k] = 1
        Ax[eq_num, i] = -2
        Ay[eq_num, i] = -2
        bx[eq_num] = 0
        by[eq_num] = 0
        eq_num += 1

    return all_locations, Ax, bx, Ay, by


class Part2(Part):
    def run(self, parser: InputParser) -> Coordinate:
        input = parser.get_input()

        vars, Ax, bx, Ay, by = build_matrices(input)
        i = vars['X']

        Ax_red, bx_red, free = gauss_jordan(Ax, bx)
        assert i not in free, [location for location, var_num in vars.items() if var_num in free]

        Ay_red, by_red, free = gauss_jordan(Ay, by)
        assert i not in free, [location for location, var_num in vars.items() if var_num in free]

        x_i = Ax_red[:, i].nonzero()
        assert len(x_i) == 1, x_i
        x = int(bx_red[x_i][0])

        y_i = Ay_red[:, i].nonzero()
        assert len(y_i) == 1, y_i
        y = int(by_red[y_i][0])
        result = Coordinate(x,y)

        log.log(log.RESULT, f'The X is at location: {result}')
        return result


part = Part2()

part.add_result(Coordinate(12567,15474))
