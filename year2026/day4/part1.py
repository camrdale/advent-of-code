from aoc.input import InputParser
from aoc import log
from aoc.runner import Part

INSTRUCTIONS = 'roygbv'


def produces_barcode(instructions: str, barcode: str) -> bool:
    if '?' in instructions:
        i = instructions.find('?')
        for instruction in INSTRUCTIONS:
            if produces_barcode(instructions[:i] + instruction + instructions[i+1:], barcode):
                return True
        return False

    candidate = instructions*(len(barcode) // len(instructions) + 1)
    for c, b in zip(candidate, barcode):
        if b != '?' and b != c:
            return False
    return True


class Part1(Part):
    def run(self, parser: InputParser) -> int:
        input = parser.get_input()

        num_instructions = 0
        for barcode in input:
            instructions = ''
            for instruction in barcode:
                instructions += instruction
                if produces_barcode(instructions, barcode):
                    break
            log.log(log.INFO, f'Barcode "{barcode}" can be made with: {instructions}')
            num_instructions += len(instructions)

        log.log(log.RESULT, f'The total number of required instructions: {num_instructions}')
        return num_instructions


part = Part1()

part.add_result(16, """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
""")

part.add_result(8027)
