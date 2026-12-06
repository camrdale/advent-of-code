import collections


def build_grid(input: list[str]) -> list[list[int]]:
    lights: dict[int, set[int]] = collections.defaultdict(set)
    for line in input:
        light, other_lights = line.split('-')
        for other_light in other_lights.split(','):
            lights[int(light)].add(int(other_light))
            lights[int(other_light)].add(int(light))

    corners = {
        light
        for light, neighbors in lights.items()
        if len(neighbors) == 2}
    sides = {
        light
        for light, neighbors in lights.items()
        if len(neighbors) <= 3}
    side_length = (len(sides) - 4) // 4 + 2

    light_grid: list[list[int]] = [[0]*side_length]
    placed: set[int] = set()
    row = 0
    column = 0
    current_light = min(corners)
    light_grid[row][column] = current_light
    placed.add(current_light)
    column += 1
    next_light = 0
    while next_light not in corners:
        for light in lights[current_light] - placed:
            if light in sides:
                next_light = light
                break
        light_grid[row][column] = next_light
        placed.add(next_light)
        column += 1
        current_light = next_light

    row += 1
    while row < side_length:
        light_grid.append([0]*side_length)
        column = 0
        current_light = next(iter(lights[light_grid[row - 1][0]] - placed))
        light_grid[row][column] = current_light
        placed.add(current_light)
        column += 1
        next_light = 0
        while next_light not in (corners if row == side_length - 1 else sides):
            for light in lights[current_light] - placed:
                if len(lights[light] & placed) == 2:
                    next_light = light
                    break
            light_grid[row][column] = next_light
            placed.add(next_light)
            column += 1
            current_light = next_light

        row += 1

    return light_grid
