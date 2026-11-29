from common import get_input_lines

PAD_1 = [['1', '2', '3'], 
         ['4', '5', '6'], 
         ['7', '8', '9']]

PAD_2 = [[ '',  '', '1',  '',  ''],
         [ '', '2', '3', '4',  ''],
         ['5', '6', '7', '8', '9'],
         [ '', 'A', 'B', 'C',  ''],
         [ '',  '', 'D',  '',  '']]

def next_pos(pos:list, instruction:str, pad:list)->list:
    for idx in range(len(instruction)):
        if instruction[idx] == 'U':
            pos[0] = pos[0] - 1 if pos[0] - 1 >= 0 and pad[pos[0] - 1][pos[1]] != '' else pos[0]
        elif instruction[idx] == 'D':
            pos[0] = pos[0] + 1 if pos[0] + 1 < len(pad) and pad[pos[0] + 1][pos[1]] != '' else pos[0]
        elif instruction[idx] == 'L':
            pos[1] = pos[1] - 1 if pos[1] - 1 >= 0 and pad[pos[0]][pos[1] - 1] != '' else pos[1]
        elif instruction[idx] == 'R':
            pos[1] = pos[1] + 1 if pos[1] + 1 < len(pad[0]) and pad[pos[0]][pos[1] + 1] != '' else pos[1]
        else:
            exit(-1)
    return pos

def part1(instructions:list[str]) -> str:
    pos = [1, 1]
    code = ''

    for instr in instructions:
        pos = next_pos(pos, instr, PAD_1)
        code += PAD_1[pos[0]][pos[1]]
    return code

def part2(instructions:list[str]) -> str:
    pos = [2, 0]
    code = ''

    for instr in instructions:
        pos = next_pos(pos, instr, PAD_2)
        code += PAD_2[pos[0]][pos[1]]
    return code

def main():
    instructions = get_input_lines('/Users/rcurtis/Workspace/AdventOfCode/2016/day02.txt')
    print(f'Part 1: {part1(instructions)}')
    print(f'Part 2: {part2(instructions)}')

if __name__ == '__main__':
    main()