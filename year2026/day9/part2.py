from aoc.input import InputParser
from aoc import log
from aoc.runner import Part

from year2026.day9.shared import Mainboard


class Part2(Part):
    def run(self, parser: InputParser) -> int:
        input = parser.get_input()

        mainboard = Mainboard(input)

        previous_unassigned = 0
        unassigned_deductions = mainboard.deduce_shapes()
        while len(unassigned_deductions) > previous_unassigned:
            log.log(log.INFO, f'Deduced {len(unassigned_deductions) - previous_unassigned} new traces, {len(unassigned_deductions)} total')
            previous_unassigned = len(unassigned_deductions)
            unassigned_deductions = mainboard.deduce_shapes(unassigned_deductions)

        mainboard.apply_deductions(unassigned_deductions)

        mainboard.more_deductions()
        log.log(log.INFO, mainboard.print_map())

        print_time = mainboard.print_time()

        log.log(log.RESULT, f'The print time of the fully repaired traces: {print_time}')
        return print_time


part = Part2()

part.add_result(662985, """
...#..
......
F...F.
L..7..
......
...#..
""")

part.add_result(50104, """
F-7
|#|
L-J
""")

part.add_result(2663193, """
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
""")

part.add_result(8753653269)
