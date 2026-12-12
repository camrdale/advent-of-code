from aoc.input import InputParser
from aoc import log
from aoc.map import Coordinate, Offset
from aoc.runner import Part

from year2026.day7.shared import parse_input


class Part1(Part):
    def run(self, parser: InputParser) -> Coordinate:
        input = parser.get_input()

        known, offsets, betweens = parse_input(input)

        num_unknown = len(offsets) + len(betweens) + 1
        while len(offsets) + len(betweens) < num_unknown:
            num_unknown = len(offsets) + len(betweens)

            new_offsets: list[tuple[str, Offset, str]] = []
            for location, offset, relative_location in offsets:
                if relative_location in known:
                    known[location] = known[relative_location].add(offset)
                else:
                    new_offsets.append((location, offset, relative_location))
            offsets = new_offsets
            
            new_betweens: list[tuple[str, str, str]] = []
            for location, between1, between2 in betweens:
                if between1 in known and between2 in known:
                    offset = known[between2].difference(known[between1])
                    assert offset.x % 2 == 0 and offset.y % 2 == 0, offset
                    between_offset = Offset(offset.x // 2, offset.y // 2)
                    known[location] = known[between1].add(between_offset)
                else:
                    new_betweens.append((location, between1, between2))
            betweens = new_betweens

        log.log(log.RESULT, f'The shovel is at location: {known['SHOVEL']}')
        return known['SHOVEL']


part = Part1()

part.add_result(Coordinate(10185,13797), """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
""")

part.add_result(Coordinate(11830,11144))
