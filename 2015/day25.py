from common import get_input_lines

def part1() -> int:
    row = 2947
    col = 3029

    diagonal = row + col - 1
    n = (diagonal - 1) * diagonal // 2 + col

    code_n = (20151125 * pow(252533, n - 1, 33554393)) % 33554393

    return code_n

def part2() -> int:
    pass

def main():
    print(f'Part 1: {part1()}')
    print(f'Part 2: {part2()}')

if __name__ == '__main__':
    main()