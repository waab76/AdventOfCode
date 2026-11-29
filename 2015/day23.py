from common import get_input_lines

def simulate(code: list, a: int, b: int) -> int:
    next_instr = 0
    
    while next_instr >= 0 and next_instr < len(code):
        cmd = code[next_instr].split()
        next_move = 1

        if cmd[0] == 'hlf':
            if cmd[1] == 'a':
                a //= 2
            else:
                b //= 2
        elif cmd[0] == 'tpl':
            if cmd[1] == 'a':
                a *= 3
            else:
                b *= 3
        elif cmd[0] == 'inc':
            if cmd[1] == 'a':
                a += 1
            else:
                b += 1
        elif cmd[0] == 'jmp':
            next_move = int(cmd[1])
        elif cmd[0] == 'jie':
            if (cmd[1] == 'a,' and (a % 2 == 0)) or (cmd[1] == 'b,' and (b % 2 == 0)):
                next_move = int(cmd[2])
        elif cmd[0] == 'jio':
            if (cmd[1] == 'a,' and a == 1) or (cmd[1] == 'b,' and b == 1):
                next_move = int(cmd[2])
        else:
            print('WTF')
            exit()
        next_instr += next_move
    return b
        

def part1(program: list) -> int:
    return simulate(program, 0, 0)

def part2(program: list) -> int:
    return simulate(program, 1, 0)

def main():
    code = get_input_lines('/Users/rcurtis/Workspace/AdventOfCode/2015/day23.txt')

    print(f'Part 1: {part1(code)}')
    print(f'Part 2: {part2(code)}')

if __name__ == '__main__':
    main()