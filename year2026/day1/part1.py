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

        most_common = sorted([(count, id) for id, count in ids.items()], reverse=True)
        most_common_ids = [id for _, id in most_common][:3]
        id_product = math.prod(most_common_ids)

        log.log(log.RESULT, f'The most common IDs are: {most_common_ids}: product of: {id_product}')
        return id_product


part = Part1()

part.add_result(186276, """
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

part.add_result(33712536)
