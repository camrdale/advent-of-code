import re

from aoc.map import Coordinate, Offset


COORDINATE = re.compile(r'([A-Z]*) is at ([0-9]*),([0-9]*)')
OFFSET = re.compile(r'([A-Z]*) is ([-+0-9]*),([-+0-9]*) from ([A-Z]*)')
BETWEEN = re.compile(r'([A-Z]*) is between ([A-Z]*) and ([A-Z]*)')


def parse_input(input: list[str]) -> tuple[
        dict[str, Coordinate],
        list[tuple[str, Offset, str]],
        list[tuple[str, str, str]]]:
    known: dict[str, Coordinate] = {}
    offsets: list[tuple[str, Offset, str]] = []
    betweens: list[tuple[str, str, str]] = []
    for line in input:
        if match := COORDINATE.fullmatch(line):
            known[match.group(1)] = Coordinate(int(match.group(2)), int(match.group(3)))
            continue
        if match := OFFSET.fullmatch(line):
            offsets.append((match.group(1), Offset(int(match.group(2)), int(match.group(3))), match.group(4)))
            continue
        if match := BETWEEN.fullmatch(line):
            betweens.append((match.group(1), match.group(2), match.group(3)))
            continue
        raise ValueError(f'Failed to parse: {line}')

    return known, offsets, betweens
