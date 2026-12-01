from common import get_input_lines

def part1(data:list[str]) -> str:
    message = []
    counts = [{} for _ in range(len(data[0]))]
    for line in data:
        for idx in range(len(line)):
            if line[idx] in counts[idx]:
                counts[idx][line[idx]] += 1
            else:
                counts[idx][line[idx]] = 1
    for c in counts:
        message.append(sorted(c, key=lambda x: -c[x])[0])
        
    return ''.join(message)

def part2(data:str) -> str:
    message = []
    counts = [{} for _ in range(len(data[0]))]
    for line in data:
        for idx in range(len(line)):
            if line[idx] in counts[idx]:
                counts[idx][line[idx]] += 1
            else:
                counts[idx][line[idx]] = 1
    for c in counts:
        message.append(sorted(c, key=lambda x: c[x])[0])
        
    return ''.join(message)

def main():
    data = get_input_lines('/Users/rcurtis/Workspace/AdventOfCode/2016/day06.txt')
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')

if __name__ == '__main__':
    main()