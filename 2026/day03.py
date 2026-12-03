from pathlib import Path
from common import get_input_lines_as_grid, grid_get

def count_squares_from(row:int, col:int, forest:list[str]) -> int:
    if grid_get(forest, row, col, '.') == '.': return 0
    sq_count = 0
    for side in range(1, min(len(forest), len(forest[0]))):
        if grid_get(forest, row, col + side, '.') == '#' and \
           grid_get(forest, row + side, col + side, '.') == '#' and \
           grid_get(forest, row + side, col, '.') == '#':
            sq_count += 1
    return sq_count

def count_twisty_squares_from(row:int, col:int, forest:list[str]) -> int:
    if grid_get(forest, row, col, '.') == '.': return 0
    sq_count = 0
    for side in range(1, min(len(forest), len(forest[0]))):
        for twist in range(side):
            if grid_get(forest, row + twist, col + side - twist, '.') == '#' and \
               grid_get(forest, row + side, col + side - 2*twist, '.') == '#' and \
               grid_get(forest, row + side - twist, col - twist, '.') == '#':
                sq_count += 1
    return sq_count

def count_squares(forest:list[str], twist:bool=False) -> int:
    sq_count = 0
    for row in range(len(forest) - 1): # Squares can't start on the bottom row
        for col in range(len(forest[0]) - 1): # Squares can't start on the last col
            if twist:
                sq_count += count_twisty_squares_from(row, col, forest)
            else:
                sq_count += count_squares_from(row, col, forest)
    return sq_count

def part1(forest:list[str]) -> int:
    return count_squares(forest)

def part2(forest:list[str]) -> int:
    return count_squares(forest, True)

def main():
    forest = get_input_lines_as_grid(Path(__file__).parent / 'day03.txt')

    print(f'Part 1: {part1(forest)}')
    print(f'Part 2: {part2(forest)}')

if __name__ == '__main__':
    main()