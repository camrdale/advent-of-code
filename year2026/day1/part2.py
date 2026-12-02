import collections
import math

from aoc.input import InputParser
from aoc import log
from aoc.runner import Part


class Part1(Part):
    def run(self, parser: InputParser) -> int:
        input = parser.get_input()

        ids: dict[int, int] = collections.defaultdict(int)
        for id in map( int, input):
            ids[id] += 1

        least_common = sorted([(count, id) for id, count in ids.items()])
        least_common_ids = [id for _, id in least_common][:3]
        id_product = math.prod(least_common_ids)

        log.log(log.RESULT, f'The least common IDs are: {least_common_ids}: product of: {id_product}')
        return id_product


part = Part1()

part.add_result(193050, """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
""")

part.add_result(39373224)
