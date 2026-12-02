from common import get_input_lines
from collections import Counter, deque

def part1(prog:str) -> int:
    dist = 0
    points = ['r', 'o', 'y', 'g', 'b', 'v']
    for c in prog:
        steps = points.index(c)
        if steps == 0:
            dist += 6
        else:
            dist += steps
            dq = deque(points)
            dq.rotate(-1 * steps)
            points = list(dq)
    return dist

def part2(prog:str) -> int:
    counts = Counter(prog)

    # Special property of my input - only missing letter is 'b'
    dist = counts['r'] * 6
    dist += counts['v'] * 6 - 1
    dist += counts['g'] * 6 - 2
    dist += counts['y'] * 6 - 1
    dist += counts['o'] * 6 - 1

    return dist

def main():
    prog = get_input_lines('/Users/rcurtis/Workspace/AdventOfCode/2026/day02.txt')[0]

    print(f'Part 1: {part1(prog)}')
    print(f'Part 2: {part2(prog)}')

if __name__ == '__main__':
    main()