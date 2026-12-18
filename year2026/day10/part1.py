from aoc.input import InputParser
from aoc import log
from aoc.map import ParsedMap, Coordinate
from aoc.runner import Part


CRYSTAL = '#'
ROBOT = '@'
SHELTER = 'S'


class Part1(Part):
    def run(self, parser: InputParser) -> int:
        input = parser.get_multipart_input()

        min_instruction_product = 1
        for region_input in input:
            region = ParsedMap(region_input, CRYSTAL + ROBOT + SHELTER)

            results: dict[Coordinate, int] = {}
            for robot in region.features[ROBOT]:
                visited, _ = region.shortest_paths(robot, Coordinate(-1,-1), features_to_avoid=CRYSTAL)
                for shelter in region.features[SHELTER]:
                    if shelter in visited:
                        log.log(log.INFO, f'Shortest path for {robot} to {shelter} in {visited[shelter]} instructions')
                        if robot not in results or visited[shelter] < results[robot]:
                            results[robot] = visited[shelter]
                            # log.log(log.INFO, f'Shortest path for {robot} is to {shelter} in {visited[shelter]} instructions')
                assert robot in results, robot
            min_instruction_product *= sum(results.values())

        log.log(log.RESULT, f'The product of the minimum instructions for each region: {min_instruction_product}')
        return min_instruction_product


part = Part1()

part.add_result(48384, """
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

part.add_result(37021630464)
