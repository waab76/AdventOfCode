from common import get_input_lines_as_grid, grid_get

UP_CONN, UP_BLOCK = '|F7', '#-JL'
RIGHT_CONN, RIGHT_BLOCK = '-J7', '#|FL'
DOWN_CONN, DOWN_BLOCK = '|JL', '#-7F'
LEFT_CONN, LEFT_BLOCK = '-FL', '#|J7'

TIMES = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

def populate_board(board:list[str])->list:
    to_check = set()

    for row in range(len(board)):
        for col in range(len(board[0])):
            if grid_get(board, row, col, '#') == '.':
                to_check.add((row, col))

    while to_check:
        row, col = to_check.pop()
        if grid_get(board, row, col, '#') != '.':
            raise ValueError(f'Tried to populate populated location at [{row}][{col}]')
        up = grid_get(board, row - 1, col, '#')
        right = grid_get(board, row, col + 1, '#')
        down = grid_get(board, row + 1, col, '#')
        left = grid_get(board, row, col - 1, '#')

        changed = True
    
        if (up in UP_CONN and down in DOWN_CONN) or (left in LEFT_BLOCK and right in RIGHT_BLOCK):
            board[row][col] = '|'
        elif (up in UP_CONN and right in RIGHT_CONN) or (left in LEFT_BLOCK and down in DOWN_BLOCK):
            board[row][col] = 'L'
        elif (up in UP_CONN and left in LEFT_CONN) or (right in RIGHT_BLOCK and down in DOWN_BLOCK):
            board[row][col] = 'J'
        elif (right in RIGHT_CONN and down in DOWN_CONN) or (left in LEFT_BLOCK and up in UP_BLOCK):
            board[row][col] = 'F'
        elif (right in RIGHT_CONN and left in LEFT_CONN) or (up in UP_BLOCK and down in DOWN_BLOCK):
            board[row][col] = '-'
        elif (down in DOWN_CONN and left in LEFT_CONN) or (up in UP_BLOCK and right in RIGHT_BLOCK):
            board[row][col] = '7'
        else:
            changed = False

        if changed:
            if '.' == up: to_check.add((row - 1, col))
            if '.' == right: to_check.add((row, col + 1))
            if '.' == down: to_check.add((row + 1, col))
            if '.' == left: to_check.add((row, col - 1))

    return board

def part1(board:list) -> int:
    print_time = 0
    for row in range(len(board)):
        for col in range(len(board[0])):
            trace = board[row][col]
            print_time += TIMES.get(trace, 0) * (1 + row + 1000 * col)
    return print_time

def part2(board:list) -> int:
    # Fill the remainder of the board such that it creates a single closed loop
    
    return part1(board)

def main():
    board = get_input_lines_as_grid('day09.txt')
    board = populate_board(board)

    print(f'Part 1: {part1(board)}')
    print(f'Part 2: {part2(board)}')

if __name__ == '__main__':
    main()