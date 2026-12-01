from common import get_input_lines
from math import prod

def part1(ids:list[int]) -> int:
    counts = {}
    for id in ids:
        if id in counts:
            counts[id] += 1
        else:
            counts[id] = 1
    counts = sorted(counts, key=lambda c: counts[c])
    product = 1
    for i in range(3):
        product *= counts.pop()
    return product

def part2(ids:list) -> int:
    counts = {}
    for id in ids:
        if id in counts:
            counts[id] += 1
        else:
            counts[id] = 1
    counts = sorted(counts, key=lambda c: -counts[c])
    product = 1
    for i in range(3):
        product *= counts.pop()
    return product

def main():
    ids = [int(x) for x in get_input_lines('day01.txt')]

    print(f'Part 1: {part1(ids)}')
    print(f'Part 2: {part2(ids)}')

if __name__ == '__main__':
    main()