from aoc.input import InputParser
from aoc import log
from aoc.runner import Part

PATTERN = 'roygbv'


class Part1(Part):
    def run(self, parser: InputParser) -> int:
        input = parser.get_input()

        distances: dict[tuple[str, str], int] = {}
        for source in PATTERN:
            for destination in PATTERN:
                distance = (PATTERN.find(destination) - PATTERN.find(source)) % len(PATTERN)
                if distance == 0:
                    distance += len(PATTERN)
                distances[source, destination] = distance

        total_distance = 0
        current = 'r'
        for next in input[0]:
            total_distance += distances[current, next]
            current = next

        log.log(log.RESULT, f'The robot travels a distance of: {total_distance}')
        return total_distance


part = Part1()

part.add_result(16, """
obbvb
""")

part.add_result(11, """
roygbv
""")

part.add_result(30, """
vbgyor
""")

part.add_result(35, """
vvvvvv
""")

part.add_result(3692)
