from common import get_input_lines

def fits(target:str, pattern:list[str]) -> bool:
    full = (pattern * len(target))[:len(target)]
    return all(t == '?' or t == f for t, f in zip(target, full))

def get_shortest_instruction(target:str) -> str:
    tgt_len = len(target)
    pattern = None
    for period in range(1, tgt_len + 1):
        candidate = True
        pattern = [None] * period
        for idx, ch in enumerate(target):
            if ch == '?':
                continue
            pos = idx % period
            if pattern[pos] is None:
                pattern[pos] = ch
            elif pattern[pos] != ch:
                candidate = False
                break
        if candidate:
            cdt_ptn = ''.join(c if c is not None else 'X' for c in pattern)
            if fits(target, cdt_ptn):
                return cdt_ptn

def part1(barcodes:list[str]) -> int:
    instructions = 0
    for barcode in barcodes:
        instr = get_shortest_instruction(barcode)
        instructions += len(instr)
    return instructions

def part2(barcodes:list[str]) -> int:
    mega_code = ''.join(barcodes)
    instr = get_shortest_instruction(mega_code)
    return len(instr)

def main():
    barcodes = get_input_lines('day04.txt')

    print(f'Part 1: {part1(barcodes)}')
    print(f'Part 2: {part2(barcodes)}')

if __name__ == '__main__':
    main()