import collections

from aoc.input import InputParser
from aoc import log
from aoc.runner import Part

PATTERN = 'roygbv'


class Part2(Part):
    def run(self, parser: InputParser) -> int:
        input = parser.get_input()

        distances: dict[str, list[tuple[int, str]]] = {}
        for source in PATTERN:
            distances[source] = []
            for destination in PATTERN:
                distance = (PATTERN.find(destination) - PATTERN.find(source)) % len(PATTERN)
                if distance == 0:
                    distance += len(PATTERN)
                distances[source].append((distance, destination))
            distances[source].sort(reverse=True)

        program: dict[str, int] = collections.defaultdict(int)
        for waypoint in input[0]:
            program[waypoint] += 1
        
        num_steps = sum(program.values())
        current = 'r'
        max_distance = 0
        while num_steps > 0:
            for distance, destination in distances[current]:
                if program[destination] > 0:
                    max_distance += distance
                    program[destination] -= 1
                    current = destination
                    break
            num_steps -= 1

        log.log(log.RESULT, f'The furthest distance the robot could travel: {max_distance}')
        return max_distance


part = Part2()

part.add_result(32, """
rybryb
""")

part.add_result(33, """
vrvbvg
""")

part.add_result(55, """
groovyyoyo
""")

part.add_result(103, """
roygbvroygbvroygbv
""")

part.add_result(6079)
