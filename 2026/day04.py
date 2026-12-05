from common import get_input_lines

def get_shortest_instr_len(target:str) -> int:
    for period in range(1, len(target) + 1):
        pattern = [None] * period
        for idx, ch in enumerate(target):
            if ch == '?':
                continue
            pos = idx % period
            if pattern[pos] is None:
                pattern[pos] = ch
            elif pattern[pos] != ch:
                break
        else:
            return period
    return len(target)

def part1(barcodes:list[str]) -> int:
    return sum(map(get_shortest_instr_len, barcodes))

def part2(barcodes:list[str]) -> int:
    return get_shortest_instr_len(''.join(barcodes))

def main():
    barcodes = get_input_lines('day04.txt')

    print(f'Part 1: {part1(barcodes)}')
    print(f'Part 2: {part2(barcodes)}')

if __name__ == '__main__':
    main()