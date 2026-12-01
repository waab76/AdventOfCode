from common import get_input_lines, print_grid
from collections import deque
from re import search

def rect(disp:list[list[str]], wide:int, tall:int) -> list[list[str]]:
    for row in range(tall):
        for col in range(wide):
            disp[row][col] = '#'
    return disp

def rotate_row(disp:list[list[str]], row:int, offset:int) -> list[list[str]]:
    new_disp = disp.copy()
    dq = deque(disp[row])
    dq.rotate(offset)
    new_disp[row] = list(dq)
    return new_disp

def rotate_col(disp:list[list[str]], col:int, offset:int) -> list[list[str]]:
    new_disp = disp.copy()
    dq = deque([disp[row][col] for row in range(len(disp))])
    dq.rotate(offset)
    for row in range(len(disp)):
        new_disp[row][col] = dq.popleft()
    return new_disp

def part1(instructions:list[str]) -> int:
    screen = [[' ' for _ in range(50)] for _ in range(6)]
    for instr in instructions:
        m = search(r'\D+(\d+)\D+(\d+)', instr)
        a = int(m.group(1))
        b = int(m.group(2))
        if 'rect' in instr:
            screen = rect(screen, a, b)
        elif 'rotate row' in instr:
            screen = rotate_row(screen, a, b)
        elif 'rotate column' in instr:
            screen = rotate_col(screen, a, b)
    lit = 0
    for row in range(len(screen)):
        for col in range(len(screen[row])):
            lit += 1 if screen[row][col] == '#' else 0
    print_grid(screen)
    return lit

def part2() -> None:
    pass

def main():
    instructions = get_input_lines('day08.txt')

    print(f'Part 1: {part1(instructions)}')
    print(f'Part 2: {part2()}')

if __name__ == '__main__':
    main()