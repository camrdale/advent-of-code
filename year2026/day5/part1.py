from aoc.input import InputParser
from aoc import log
from aoc.runner import Part

from year2026.day5.shared import parse_button


class Part1(Part):
    def run(self, parser: InputParser) -> int:
        input = parser.get_input()

        buttons = [
            parse_button(button_input)
            for button_input in input[0].split(' ')
        ]

        number0 = [0]
        number1 = [
            button.apply(number)
            for button in buttons
            for number in number0
        ]
        number2 = [
            button.apply(number)
            for button in buttons
            for number in number1
        ]
        number3 = [
            button.apply(number)
            for button in buttons
            for number in number2
        ]
        all_numbers = set(number0) | set(number1) | set(number2) | set(number3)
        sum_numbers = sum(all_numbers)

        log.log(log.RESULT, f'The sum of numbers reachable in 3: {sum_numbers}')
        return sum_numbers


part = Part1()

part.add_result(4268, """
[9] [*9] [/2] [1->9] [oct] [bksp]
""")

part.add_result(14502)
