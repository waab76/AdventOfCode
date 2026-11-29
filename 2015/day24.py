from common import get_input_lines
from itertools import combinations
from math import prod

def is_valid_load(load:list[int], splits:int, packages:list[int]) -> bool:
    target = sum(packages) // splits
    if sum(load) != target:
        return False
    if splits <= 2:
        return True
    remaining = [item for item in packages if item not in load]
    for i in range(1, len(remaining)):
        for combo in combinations(remaining, i):
            if is_valid_load(combo, splits - 1, remaining):
                return True
    return False

def smallest_load(packages:list[int], splits:int) -> int:
    target = sum(packages) // splits
    size = 1

    while True:
        candidates = [c for c in combinations(packages, size) if sum(c) == target]
        for candidate in sorted(candidates, key=prod):
            if is_valid_load(candidate, splits, packages):
                return prod(candidate)
        size += 1

def part1(packages: list) -> int:
    return smallest_load(packages, 3)

def part2(packages: list) -> int:
    return smallest_load(packages, 4)

def main():
    packages = [int(x) for x in get_input_lines('/Users/rcurtis/Workspace/AdventOfCode/2015/day24.txt')]

    print(f'Part 1: {part1(packages)}')
    print(f'Part 2: {part2(packages)}')

if __name__ == '__main__':
    main()