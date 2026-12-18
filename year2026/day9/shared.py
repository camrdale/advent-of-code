from aoc import log
from aoc.map import Coordinate, ParsedMap, Offset, NEIGHBORS, UP, DOWN, LEFT, RIGHT
from aoc.sets import DisjointSet


OBSTRUCTION = '#'
UNKNOWN = '.'
OUTSIDE = ''
VERTICAL = '|'
HORIZONTAL = '-'
BELOW_RIGHT = 'F'
BELOW_LEFT = '7'
ABOVE_RIGHT = 'L'
ABOVE_LEFT = 'J'
TRACES: dict[str, int] = {
    VERTICAL: 2,
    HORIZONTAL: 3,
    BELOW_RIGHT: 5,
    BELOW_LEFT: 7,
    ABOVE_RIGHT: 11,
    ABOVE_LEFT: 13
}

ANYTHING = set(TRACES.keys())
HAS_BELOW = {VERTICAL, BELOW_RIGHT, BELOW_LEFT}
HAS_ABOVE = {VERTICAL, ABOVE_RIGHT, ABOVE_LEFT}
HAS_LEFT = {HORIZONTAL, BELOW_LEFT, ABOVE_LEFT}
HAS_RIGHT = {HORIZONTAL, BELOW_RIGHT, ABOVE_RIGHT}
NOT_BELOW = ANYTHING.difference(HAS_BELOW)
NOT_ABOVE = ANYTHING.difference(HAS_ABOVE)
NOT_LEFT = ANYTHING.difference(HAS_LEFT)
NOT_RIGHT = ANYTHING.difference(HAS_RIGHT)

# Valid neighbors in the directions: [UP, RIGHT, DOWN, LEFT]
VALID_NEIGHBORS: dict[str, tuple[set[str],set[str],set[str],set[str]]] = {
    VERTICAL: (HAS_BELOW, NOT_LEFT, HAS_ABOVE, NOT_RIGHT),
    HORIZONTAL: (NOT_BELOW, HAS_LEFT, NOT_ABOVE, HAS_RIGHT),
    BELOW_RIGHT: (NOT_BELOW, HAS_LEFT, HAS_ABOVE, NOT_RIGHT),
    BELOW_LEFT: (NOT_BELOW, NOT_LEFT, HAS_ABOVE, HAS_RIGHT),
    ABOVE_RIGHT: (HAS_BELOW, HAS_LEFT, NOT_ABOVE, NOT_RIGHT),
    ABOVE_LEFT: (HAS_BELOW, NOT_LEFT, NOT_ABOVE, HAS_RIGHT),
    UNKNOWN: (ANYTHING, ANYTHING, ANYTHING, ANYTHING),
    OBSTRUCTION: (NOT_BELOW, NOT_LEFT, NOT_ABOVE, NOT_RIGHT),
    OUTSIDE: (NOT_BELOW, NOT_LEFT, NOT_ABOVE, NOT_RIGHT)
}

NEIGHBOR_OFFSETS: dict[str, tuple[Offset, Offset]] = {
    VERTICAL: (UP, DOWN),
    HORIZONTAL: (LEFT, RIGHT),
    BELOW_RIGHT: (RIGHT, DOWN),
    BELOW_LEFT: (LEFT, DOWN),
    ABOVE_RIGHT: (RIGHT, UP),
    ABOVE_LEFT: (LEFT, UP),
}


class Mainboard:
    def __init__(self, lines: list[str]):
        parsed_map = ParsedMap(lines, ''.join([OBSTRUCTION, UNKNOWN] + list(TRACES.keys())))
        self.max_x = parsed_map.max_x
        self.max_y = parsed_map.max_y
        self.tour_length = (self.max_x + 1) * (self.max_y + 1) - len(parsed_map.features[OBSTRUCTION])
        self.mainboard_map: dict[Coordinate, str] = {}
        for trace, locations in parsed_map.features.items():
            for location in locations:
                self.mainboard_map[location] = trace
        self.disjoint_set = DisjointSet[Coordinate]()
        for location, trace in self.mainboard_map.items():
            if trace in NEIGHBOR_OFFSETS:
                self.disjoint_set.add(location)
                for neighbor_offset in NEIGHBOR_OFFSETS[trace]:
                    neighbor = location.add(neighbor_offset)
                    self.disjoint_set.add(neighbor)
                    self.disjoint_set.union(location, neighbor)
        self.disjoint_sets = self.disjoint_set.sets()

    def at_location(self, coordinate: Coordinate, unassigned_deductions: dict[Coordinate, str]) -> str:
        trace = self.mainboard_map.get(coordinate)
        if trace is None or trace == UNKNOWN:
            unassigned_trace = unassigned_deductions.get(coordinate)
            if unassigned_trace:
                return unassigned_trace
        if trace is None:
            return ''
        return trace

    def print_map(self, unassigned_deductions: dict[Coordinate, str] | None = None) -> str:
        deductions = {} if unassigned_deductions is None else unassigned_deductions
        s = ''
        for y in range(0, self.max_y + 1):
            for x in range(0, self.max_x + 1):
                s += self.at_location(Coordinate(x,y), deductions)
            s += '\n'
        return s
    
    def print_time(self) -> int:
        print_time = 0
        for location, trace in self.mainboard_map.items():
            print_time += TRACES.get(trace, 0) * (1 + location.y + location.x * 1000)
        return print_time

    def possibilities(self, location: Coordinate, unassigned_deductions: dict[Coordinate, str]) -> set[str]:
        if self.at_location(location, unassigned_deductions) != UNKNOWN:
            return {self.at_location(location, unassigned_deductions)}
        possibilities: set[str] = set(ANYTHING)
        for i, neighbor in enumerate(NEIGHBORS):
            possibilities &= VALID_NEIGHBORS[self.at_location(location.add(neighbor.negate()), unassigned_deductions)][i]
        return possibilities

    def deduce_shapes(self, unassigned_deductions: dict[Coordinate, str] | None = None) -> dict[Coordinate, str]:
        if unassigned_deductions is None:
            deductions = {}
            x_range = range(0, self.max_x + 1)
            y_range = range(0, self.max_y + 1)
        else:
            deductions = dict(unassigned_deductions)
            x_range = range(max(0, min(coord.x for coord in deductions) - 1), min(self.max_x + 1, max(coord.x for coord in deductions) + 2))
            y_range = range(max(0, min(coord.y for coord in deductions) - 1), min(self.max_y + 1, max(coord.y for coord in deductions) + 2))

        for y in y_range:
            for x in x_range:
                location = Coordinate(x,y)
                if self.at_location(location, deductions) != UNKNOWN:
                    continue
                possibilities = self.possibilities(location, deductions)
                if len(possibilities) == 0:
                    raise ValueError(f'No possibilities found for {location} with: {deductions}')
                if len(possibilities) == 1:
                    trace = next(iter(possibilities))
                    deductions[location] = trace

        return deductions

    def apply_deductions(self, unassigned_deductions: dict[Coordinate, str]):
        self.mainboard_map.update(unassigned_deductions)
        for location, trace in unassigned_deductions.items():
            self.disjoint_set.add(location)
            for neighbor_offset in NEIGHBOR_OFFSETS[trace]:
                neighbor = location.add(neighbor_offset)
                self.disjoint_set.add(neighbor)
                self.disjoint_set.union(location, neighbor)
        self.disjoint_sets = self.disjoint_set.sets()

    def candidate_locations(self) -> dict[Coordinate, set[str]]:
        """Find candidate locations for advanced deductions that only have 2 possibilities"""
        min_possibilities = len(self.mainboard_map)
        candidates: dict[Coordinate, set[str]] = {}
        for y in range(0, self.max_y + 1):
            for x in range(0, self.max_x + 1):
                location = Coordinate(x,y)
                if self.at_location(location, {}) != UNKNOWN:
                    continue
                possibilities = self.possibilities(location, {})
                if len(possibilities) == 2:
                    candidates[location] = possibilities
                min_possibilities = min(min_possibilities, len(possibilities))
        if min_possibilities > 2 and min_possibilities < len(self.mainboard_map):
            raise ValueError(f'Failed to find candidate locations, min: {min_possibilities}')
        return candidates

    def contains_invalid_cycle(self, unassigned_deductions: dict[Coordinate, str]) -> bool:        
        """Check if applying the deductions results in a cycle that isn't the entire board."""
        merged_sets = self.disjoint_sets
        # Merge the new deductions into the current disjoint set result.
        for location, trace in unassigned_deductions.items():
            set_to_merge = {location}
            for neighbor_offset in NEIGHBOR_OFFSETS[trace]:
                neighbor = location.add(neighbor_offset)
                set_to_merge.add(neighbor)
            new_merged_sets = [s for s in merged_sets if len(s & set_to_merge) == 0]
            base: set[Coordinate] = set()
            new_merged_sets.append(base.union(set_to_merge, *[s for s in merged_sets if len(s & set_to_merge) != 0]))
            merged_sets = new_merged_sets

        for location_set in merged_sets:
            # Set of locations is a cycle if all are assigned values, none are unknown.
            if sum(1 for location in location_set if self.at_location(location, unassigned_deductions) == UNKNOWN) == 0:
                return len(location_set) != self.tour_length
        return False

    def valid_deduction(self, candidate: Coordinate, trace: str) -> dict[Coordinate, str] | None:
        """Returns the unassigned deductions if this trace is valid for this location, None otherwise."""
        unassigned_deductions = {candidate: trace}
        previous_unassigned = 0
        while len(unassigned_deductions) > previous_unassigned:
            previous_unassigned = len(unassigned_deductions)
            try:
                unassigned_deductions = self.deduce_shapes(unassigned_deductions)
            except ValueError:
                return None
        if self.contains_invalid_cycle(unassigned_deductions):
            return None
        return unassigned_deductions

    def more_deductions(self):
        while candidates := self.candidate_locations():
            for i, (candidate, traces) in enumerate(candidates.items()):
                # Check if the candidate was assigned by a previous deduction loop.
                if self.mainboard_map[candidate] != UNKNOWN:
                    continue

                # Find which of the possible traces for this location could be valid.
                valid_traces: dict[str, dict[Coordinate, str]] = {}
                for trace in traces:
                    unassigned_deductions = self.valid_deduction(candidate, trace)
                    if unassigned_deductions:
                        valid_traces[trace] = unassigned_deductions
                assert len(valid_traces) > 0, (candidate, traces)

                # If there's only one, it must be correct, apply it.
                if len(valid_traces) == 1:
                    trace, unassigned_deductions = next(iter(valid_traces.items()))
                    self.apply_deductions(unassigned_deductions)
                    log.log(log.INFO, f'Candidate {i}/{len(candidates)}, applied {trace} for ({candidate.x},{candidate.y}) resulting in {len(unassigned_deductions)} new deductions')
