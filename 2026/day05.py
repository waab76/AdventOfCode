from common import bfs
from functools import cache

buttons = [lambda v: 1 if v == 0 else 10 * v + 1, 
           lambda v: v * 6,
           lambda v: 8 if v == 0 else 10 * v + 8,
           lambda v: int(str(v).replace('0', '5')),
           lambda v: v // 3,
           lambda v: int(f'{v:o}'),
           lambda v: v // 10,
           lambda v: int(str(v).replace('1', '9')),
           lambda v: v * 7
        ]

@cache
def reachable(value:int, steps_left:int) -> frozenset[int]:
    if steps_left == 0:
        return frozenset({value})
    result = {value}
    for button in buttons:
        result |= reachable(button(value), steps_left - 1)
    return frozenset(result)

def part1() -> int:
    possible = reachable(0, 3)
    return sum(possible)

def part2() -> int:
    seen = bfs(0, lambda val: (result for b in buttons if (result := b(val)) < 10000))
    return sum(seen)

def main():
    print(f'Part 1: {part1()}')
    print(f'Part 2: {part2()}')

if __name__ == '__main__':
    main()