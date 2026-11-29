from common import get_input_lines, DIRS4

def part1(directions:list) -> int:
    position = [0, 0]
    facing = 0

    for direction in directions:
        if direction[0] == 'R':
            facing = (facing + 1) % 4
        else:
            facing = (facing - 1) % 4

        position[0] += DIRS4[facing][0] * direction[1]
        position[1] += DIRS4[facing][1] * direction[1]

    return abs(position[0]) + abs(position[1])

def part2(directions:list) -> int:
    position = [0, 0]
    facing = 0

    visited = {(0, 0)}

    for direction in directions:
        if direction[0] == 'R':
            facing = (facing + 1) % 4
        else:
            facing = (facing - 1) % 4

        for _ in range(direction[1]):
            position[0] += DIRS4[facing][0]
            position[1] += DIRS4[facing][1]

            if tuple(position) not in visited:
                visited.add(tuple(position))
            else:
                return abs(position[0]) + abs(position[1])
    return -1

def main():
    directions = [(item[0], int(item[1:])) for item in get_input_lines('/Users/rcurtis/Workspace/AdventOfCode/2016/day01.txt')[0].split(', ')]
    
    print(f'Part 1: {part1(directions)}')
    print(f'Part 2: {part2(directions)}')

if __name__ == '__main__':
    main()