import math

from aoc.input import InputParser
from aoc import log
from aoc.runner import Part


START = 100000000000000


class Part2(Part):
    def run(self, parser: InputParser) -> str:
        input = parser.get_input()

        seed = input[0].split(' ')[1]
        start = START + int(input[1].split(' ')[2])
        length = int(input[2].split(' ')[2])

        def position(i: int) -> str:
            """Find the letter at position i recursively by backtracking to where the letter came from."""
            if i < len(seed):
                return seed[i]

            # Length of password string p(n) after step n: seed_length + n*(n+1)/2
            # Find in which step n the letter at position i was first written.
            # Solution to seed_length + n*(n+1)/2 > i
            n = math.floor((math.sqrt(8*i - 8*len(seed) + 1) - 1) / 2) + 1

            # Offset into the substring that was appended to the previous password string p(n-1) in step n.
            offset = i - (len(seed) + n * (n - 1) // 2)

            # Substring is reverse of second half of previous password string p(n-1).
            next = 2*n - offset - 2

            # Recursively find the character at that position.
            return position(next)

        password = ''
        for i in range(start - 1, start + length - 1):
            password += position(i)

        log.log(log.RESULT, f'The password is: {password}')
        return password


part = Part2()

part.add_result('edebcaac', """
Seed: abcde
Password start: 60
Password length: 8
""")

part.add_result('cwjppcvhfcwjhqhf')
