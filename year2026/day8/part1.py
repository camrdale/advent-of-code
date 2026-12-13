from aoc.input import InputParser
from aoc import log
from aoc.runner import Part


class Part1(Part):
    def run(self, parser: InputParser) -> str:
        input = parser.get_input()

        seed = input[0].split(' ')[1]
        start = int(input[1].split(' ')[2])
        length = int(input[2].split(' ')[2])

        password = seed
        n = 0
        while len(password) < start + length:
            n += 1
            password += password[n-1:n+n-1][::-1]

        password = password[start-1:start+length-1]
        log.log(log.RESULT, f'The password is: {password}')
        return password


part = Part1()

part.add_result('dceacbed', """
Seed: abcde
Password start: 60
Password length: 8
""")

part.add_result('hfcwjvcpqhvwjpqh')
