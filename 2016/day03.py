from common import get_input_lines

def is_tri(input:list[int]) -> bool:
    sort_in = sorted(input, reverse=True)
    return sort_in[0] < sort_in[1] + sort_in[2]

def part1(ins:list[list[int]]) -> int:
    valid = 0
    for input in ins:
        valid += 1 if is_tri(input) else 0
    return valid

def part2(ins:list[list[int]]) -> int:
    valid = 0
    for row in range(0, len(ins), 3):
        for col in range(3):
            valid += 1 if is_tri([ins[row][col], ins[row + 1][col], ins[row+2][col]]) else 0
    return valid

def main():
    inputs = [[int(x) for x in line.split()] for line in get_input_lines('/Users/rcurtis/Workspace/AdventOfCode/2016/day03.txt')]

    print(f'Part 1: {part1(inputs)}')
    print(f'Part 2: {part2(inputs)}')

if __name__ == '__main__':
    main()