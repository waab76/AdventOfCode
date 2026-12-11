from common import DIRS4, get_input_lines
from collections import deque
from functools import cache
from math import prod

def parse_regions(raw:list[str]) -> list[list[str]]:
    regions = list()

    new_region = list()
    for line in raw:
        if len(line) > 0:
            new_region.append(line)
        else:
            regions.append(new_region)
            new_region = list()
    regions.append(new_region)

    return regions

def get_min_moves(region:list[str])->int:
    shelters = list()
    robots = list()
    for row in range(len(region)):
        for col in range(len(region[0])):
            if region[row][col] == '@':
                robots.append((row, col))
            elif region[row][col] == 'S':
                shelters.append((row, col))
    paths = [[999_999_999 for _ in range(len(shelters))] for _ in range(len(robots))]

    for shelter in shelters:
        # Compute shortest path to each robot start and store in paths
        distances = {shelter: 0}
        to_check = deque([shelter])
        while to_check:
            row, col = to_check.popleft()
            for row_off, col_off in DIRS4:
                next_cell = (row + row_off, col + col_off)
                if region[next_cell[0]][next_cell[1]] != '#' and \
                   next_cell not in distances:
                    distances[next_cell] = distances[(row, col)] + 1
                    to_check.append(next_cell)
        # Add entries to paths for robot/shelter combos
        for robot in robots:
            if robot in distances:
                paths[robots.index(robot)][shelters.index(shelter)] = distances[robot]

    @cache
    def best(robot:int, taken:int):
        if robot == len(robots):
            return 0
        return min(
            paths[robot][shelter] + best(robot + 1, taken | (1 << shelter))
            for shelter in range(len(shelters))
            if not taken & (1 << shelter)
        )

    return best(0, 0)

def part1(regions:list[list[str]]) -> int:
    return prod([get_min_moves(region) for region in regions])

def part2() -> int:
    return 0

def main():
    regions = parse_regions(get_input_lines('day10.txt'))
    
    print(f'Part 1: {part1(regions)}')
    print(f'Part 2: {part2()}')

if __name__ == '__main__':
    main()