from common import get_input_lines
from math import isqrt

def parse_input(data:list[str]) -> tuple:
    seed = data[0].split()[1]
    pass_start = int(data[1].split()[2])
    pass_len = int(data[2].split()[2])

    return (seed, pass_start, pass_len)

def part1(seed:str, pass_start:int, pass_len:int) -> str:
    expanded = seed
    n = 0
    while len(expanded) < pass_start + pass_len:
        expanded += expanded[n:2*n+1][::-1]
        n += 1
    return expanded[pass_start - 1:pass_start - 1 + pass_len]

def char_at(pos:int, seed:str) -> str:
    seed_len = len(seed)
    if pos < seed_len:
        return seed[pos]
    pos_after_seed = pos - seed_len
    seg_num = (isqrt(8*pos_after_seed + 1) - 1) // 2
    offset_in_seg = pos_after_seed - seg_num*(seg_num + 1) // 2
    copied_from = 2*seg_num - offset_in_seg
    return char_at(copied_from, seed)

def part2(seed:str, pass_start:int, pass_len:int) -> str:
    return ''.join([char_at(idx, seed) for idx in range(pass_start - 1, pass_start - 1 + pass_len)])

def main():
    seed, pass_start, pass_len = parse_input(get_input_lines('day08.txt'))

    print(f'Part 1: {part1(seed, pass_start, pass_len)}')
    print(f'Part 2: {part2(seed, pass_start + 100000000000000, pass_len)}')

if __name__ == '__main__':
    main()