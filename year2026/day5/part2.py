from aoc.input import InputParser
from aoc import log
from aoc.runner import Part

from year2026.day5.shared import parse_button


class Part2(Part):
    def run(self, parser: InputParser) -> int:
        input = parser.get_input()

        buttons = [
            parse_button(button_input)
            for button_input in input[0].split(' ')
        ]

        numbers = set([0])

        current_numbers = 0
        while len(numbers) > current_numbers:
            current_numbers = len(numbers)
            for number in list(numbers):
                for button in buttons:
                    new_number = button.apply(number)
                    if new_number < 10000:
                        numbers.add(new_number)

        sum_numbers = sum(numbers)

        log.log(log.RESULT, f'The sum of numbers reachable in any number of presses: {sum_numbers}')
        return sum_numbers


part = Part2()

part.add_result(35332647, """
[9] [*9] [/2] [1->9] [oct] [bksp]
""")

part.add_result(41934935)
