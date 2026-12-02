from common import get_input_lines
import re

class Bot:
    id = None
    lo = None
    hi = None
    has = None

    def __init__(self, id:str, low:str, hi:str):
        self.id = id
        self.lo = low
        self.hi = hi
        self.has = []

bots = {}
outs = {}

def load_data(rules:list[str]) -> None:
    rules.sort()
    for rule in rules:
        if 'value' in rule:
            m = re.search(r'value (\d+) goes to bot (\d+)', rule)
            value = int(m.group(1))
            id = f'b-{m.group(2)}'
            bots[id].has.append(value)
        else:
            m = re.search(r'bot (\d+) gives low to (\w+) (\d+) and high to (\w+) (\d+)', rule)
            id = f'b-{m.group(1)}'
            lo = f'{m.group(2)[0]}-{m.group(3)}'
            hi = f'{m.group(4)[0]}-{m.group(5)}'
            bots[id] = Bot(id, lo, hi)

def part1(rules:list[str]) -> str:
    load_data(rules)

    while True:
        for bot in bots.values():
            if len(bot.has) == 2:
                bot.has.sort()
                if bot.has == [17, 61]:
                    return bot.id
                if 'o' in bot.lo:
                    if bot.lo in outs:
                        outs[bot.lo].append(bot.has[0])
                    else:
                        outs[bot.lo] = [bot.has[0]]
                else:
                    if len(bots[bot.lo].has) == 2:
                        next
                    bots[bot.lo].has.append(bot.has[0])
                if 'o' in bot.hi:
                    if bot.hi in outs:
                        outs[bot.hi].append(bot.has[1])
                    else:
                        outs[bot.hi] = [bot.has[1]]
                else:
                    if len(bots[bot.hi].has) == 2:
                        next
                    bots[bot.hi].has.append(bot.has[1])
                bot.has = []
    return 'Fail'

def part2(rules:list[str]) -> int:
    load_data(rules)

    while 'o-0' not in outs or 'o-1' not in outs or 'o-2' not in outs:
        for bot in bots.values():
            if len(bot.has) == 2:
                bot.has.sort()
                if 'o' in bot.lo:
                    if bot.lo in outs:
                        outs[bot.lo].append(bot.has[0])
                    else:
                        outs[bot.lo] = [bot.has[0]]
                else:
                    if len(bots[bot.lo].has) == 2:
                        next
                    bots[bot.lo].has.append(bot.has[0])
                if 'o' in bot.hi:
                    if bot.hi in outs:
                        outs[bot.hi].append(bot.has[1])
                    else:
                        outs[bot.hi] = [bot.has[1]]
                else:
                    if len(bots[bot.hi].has) == 2:
                        next
                    bots[bot.hi].has.append(bot.has[1])
                bot.has = []
    return outs['o-0'][0] * outs['o-1'][0] * outs['o-2'][0]

def main():
    rules = get_input_lines('/Users/rcurtis/Workspace/AdventOfCode/2016/day10.txt')
    print(f'Part 1: {part1(rules)}')
    print(f'Part 2: {part2(rules)}')

if __name__ == '__main__':
    main()