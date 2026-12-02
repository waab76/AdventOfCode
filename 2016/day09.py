from common import get_input_lines
import re

def decompress(input:str) -> str:
    output = ''
    m = re.search(r'\w*\((\d+)x(\d+)\).*', input)
    while m:
        length = int(m.group(1))
        reps = int(m.group(2))
        marker = f'({length}x{reps})'
        m_start = input.find(marker)
        output += input[:m_start]
        input = input[m_start + len(marker):]
        frag = input[:length]
        input = input[length:]
        for _ in range(reps):
            output += frag
        m = re.search(r'\w*\((\d+)x(\d+)\).*', input)
    output += input
    return output

def part1(input:str) -> int:
    return len(decompress(input))

def decompress_v2(input:str) -> int:
    output_len = 0
    m = re.search(r'\w*\((\d+)x(\d+)\).*', input)
    while m:
        length = int(m.group(1))
        reps = int(m.group(2))
        marker = f'({length}x{reps})'
        m_start = input.find(marker)
        output_len += m_start
        input = input[m_start + len(marker):]
        frag_len = decompress_v2(input[:length])
        input = input[length:]
        output_len += frag_len * reps
        m = re.search(r'\w*\((\d+)x(\d+)\).*', input)
    output_len += len(input)
    return output_len

def part2(input:str) -> int:
    return decompress_v2(input)

def main():
    input = get_input_lines('/Users/rcurtis/Workspace/AdventOfCode/2016/day09.txt')[0]

    print(f'Part 1: {part1(input)}')
    print(f'Part 2: {part2(input)}')

if __name__ == '__main__':
    main()