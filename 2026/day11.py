from common import get_input_lines

def exec_instr(acc:int, instr:str) -> int:
    instr_parts = instr.split()
    if len(instr_parts) > 5:
        if not eval(' '.join(instr_parts[6:])):
            return acc
    return eval(' '.join(instr_parts[2:5]))

def part1(instructions:list[str]) -> int:
    acc = 2026
    for instr in instructions:
        acc = exec_instr(acc, instr)
    return acc

def get_valid_inputs(acc:int, instr:str) -> list[int]:
    instr_parts = instr.split()
    valid_ins = []
    
    
    if len(instr_parts) > 5:
        pass

    return [acc]


def part2(instructions:list[str]) -> int:
    valid_inputs = set()
    actual_outputs = [2026]
    instructions.reverse()

    for instr in instructions:
        valid_inputs = set()
        for output in actual_outputs:
            valid_inputs.add(get_valid_inputs(output, instr))
        actual_outputs = valid_inputs.copy()


    return len(valid_inputs)

def main():
    instructions = get_input_lines('day11t.txt')

    print(f'Part 1: {part1(instructions)}')
    print(f'Part 2: {part2(instructions)}')

if __name__ == '__main__':
    main()