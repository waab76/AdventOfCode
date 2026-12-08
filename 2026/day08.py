from common import get_input_lines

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

def part2(seed:str, pass_start:int, pass_len:int) -> str:
    return ''

def main():
    seed, pass_start, pass_len = parse_input(get_input_lines('day08.txt'))

    print(f'Part 1: {part1(seed, pass_start, pass_len)}')
    print(f'Part 2: {part2(seed, pass_start + 100000000000000, pass_len)}')

if __name__ == '__main__':
    main()