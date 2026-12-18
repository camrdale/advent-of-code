from collections.abc import Iterable
import heapq
from typing import NamedTuple

from aoc.input import InputParser
from aoc import log
from aoc.map import ParsedMap, Coordinate, NEIGHBORS
from aoc.runner import Part


CRYSTAL = '#'
ROBOT = '@'
SHELTER = 'S'


class Path(NamedTuple):
    # Current length plus minimum possible distance from all locations to ending locations.
    estimated_length: int
    length: int
    locations: tuple[Coordinate, ...]
    previous: frozenset[tuple[Coordinate, ...]]


class CrystalRegion(ParsedMap):
    def __init__(self, lines: list[str]):
        super().__init__(lines, CRYSTAL + ROBOT + SHELTER)

    def find_shelters(self) -> dict[Coordinate, Coordinate]:
        """Find the corresponding shelters for each robot."""
        shelters: dict[Coordinate, Coordinate] = {}
        for robot in self.features[ROBOT]:
            visited, _ = self.shortest_paths(robot, Coordinate(-1,-1), features_to_avoid=CRYSTAL)
            for shelter in self.features[SHELTER]:
                if shelter in visited:
                    assert robot not in shelters, (shelters, robot, shelter)
                    shelters[robot] = shelter
        return shelters

    def find_shelter_paths(self, shelters: Iterable[Coordinate]) -> dict[Coordinate, dict[Coordinate, int]]:
        """Find the minimum distance to each shelter from all possible locations."""
        shelter_paths: dict[Coordinate, dict[Coordinate, int]] = {}
        for shelter in shelters:
            visited, _ = self.shortest_paths(shelter, Coordinate(-1,-1), features_to_avoid=CRYSTAL)
            shelter_paths[shelter] = visited
        return shelter_paths

    def min_distance_to_shelters(self, starting_locations: Iterable[Coordinate], 
            ending_locations: Iterable[Coordinate],
            shelter_paths: dict[Coordinate, dict[Coordinate, int]]) -> int:
        """Calculate the minimum additional distance needed to get all locations to a shelter."""
        return max(
            shelter_paths[e][s]
            for s, e in zip(starting_locations, ending_locations))

    def next_all_robot_paths(self, path: Path, ending_locations: tuple[Coordinate, ...],
                             shelter_paths: dict[Coordinate, dict[Coordinate, int]]) -> list['Path']:
        """Calculate next possible paths resulting from a move in any direction."""
        new_previous = path.previous.union((path.locations,))
        next_paths: list[Path] = []
        for offset in NEIGHBORS:
            next_locations: list[Coordinate] = []
            for location in path.locations:
                next_location = location.add(offset)
                if next_location in self.features[CRYSTAL]:
                    next_locations.append(location)
                else:
                    next_locations.append(next_location)
            
            next_paths.append(Path(
                path.length + 1 + self.min_distance_to_shelters(next_locations, ending_locations, shelter_paths),
                path.length + 1, tuple(next_locations), new_previous))
        return next_paths

    def all_robot_shortest_paths(
            self,
            starting_locations: tuple[Coordinate, ...], 
            ending_locations: tuple[Coordinate, ...]) -> Path:
        """Find the paths that get all robots to a shelter."""
        shelter_paths = self.find_shelter_paths(ending_locations)
        shortest_path: Path | None = None
        visited: dict[tuple[Coordinate, ...], int] = {}
        paths_to_try: list[Path] = []
        heapq.heappush(paths_to_try, Path(
            self.min_distance_to_shelters(starting_locations, ending_locations, shelter_paths),
            0, starting_locations, frozenset()))

        while paths_to_try:
            path = heapq.heappop(paths_to_try)
            if path.locations in visited and visited[path.locations] <= path.length:
                continue
            visited[path.locations] = path.length
            if shortest_path is not None and path.estimated_length >= shortest_path.length:
                continue

            if path.locations == ending_locations:
                if shortest_path is None or path.length < shortest_path.length:
                    shortest_path = path

            for next_path in self.next_all_robot_paths(path, ending_locations, shelter_paths):
                heapq.heappush(paths_to_try, next_path)

        if shortest_path is None:
            raise ValueError(f'Failed to find the ending locations')
        return shortest_path


class Part2(Part):
    def run(self, parser: InputParser) -> int:
        input = parser.get_multipart_input()

        min_instruction_product = 1
        for region_input in input:
            region = CrystalRegion(region_input)

            shelters = region.find_shelters()
            starting_locations: list[Coordinate] = []
            ending_locations: list[Coordinate] = []
            for robot, shelter in shelters.items():
                starting_locations.append(robot)
                ending_locations.append(shelter)

            path = region.all_robot_shortest_paths(tuple(starting_locations), tuple(ending_locations))
            log.log(log.INFO, f'Found shortest path of length: {path.length}')
            min_instruction_product *= path.length

        log.log(log.RESULT, f'The product of the minimum instructions for each region: {min_instruction_product}')
        return min_instruction_product


part = Part2()

part.add_result(11424, """
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
""")

part.add_result(677055600)
