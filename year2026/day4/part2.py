import itertools

from aoc.input import InputParser
from aoc import log
from aoc.runner import Part


def can_produce_barcode(num_instructions: int, barcode: str) -> bool:
    instructions = [
        barcode[i:i + num_instructions]
        for i in range(0, len(barcode), num_instructions)]
    for possibilities in itertools.zip_longest(*instructions):
        unique_possibilities = set(possibilities) - set(['?', None])
        if len(unique_possibilities) > 1:
            return False
    return True


def num_instructions(barcode: str) -> int:
    for i in range(1, len(barcode)):
        if can_produce_barcode(i, barcode):
            return i
    return len(barcode)


class Part2(Part):
    def run(self, parser: InputParser) -> int:
        input = parser.get_input()

        barcode = ''.join(input)
        total_instructions = num_instructions(barcode)

        log.log(log.RESULT, f'The total number of required instructions: {total_instructions}')
        return total_instructions


part = Part2()

part.add_result(16, """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
""")

part.add_result(1696)
