from common import get_input_lines
import re

ROOM_PATTERN = '(\w+[-\w+]*)-(\d+)\[(\w+)\]'

class Room:
    encrypted_name = ''
    sector = 0
    checksum = ''

    def __init__(self, input:str):
        m = re.search(ROOM_PATTERN, input)
        self.encrypted_name = m.group(1)
        self.sector = int(m.group(2))
        self.checksum = m.group(3)

    def gen_checksum(self) -> str:
        counts = {}
        for idx in range(len(self.encrypted_name)):
            if self.encrypted_name[idx] in counts:
                counts[self.encrypted_name[idx]] += 1
            elif self.encrypted_name[idx] != '-':
                counts[self.encrypted_name[idx]] = 1
        return ''.join(sorted(counts, key=lambda c: (-counts[c], c))[0:5])

    def is_real(self)->bool:
        return self.gen_checksum() == self.checksum

    def decrypt(self) -> str:
        decrypted = []
        for idx in range(len(self.encrypted_name)):
            if self.encrypted_name[idx] == '-':
                decrypted.append(' ')
            else:
                offset = ord(self.encrypted_name[idx]) - ord('a')
                offset += self.sector
                offset %= 26
                decrypted.append(chr(ord('a') + offset))
        return ''.join(decrypted)

def part1(rooms:list[Room]) -> int:
    sector_sum = 0
    for room in rooms:
        sector_sum += room.sector if room.is_real() else 0
    return sector_sum

def part2(rooms:list[Room]) -> int:
    for room in rooms:
        if room.is_real():
            if 'northpole object storage' in room.decrypt():
                return room.sector
    return 0

def main():
    rooms = [Room(line) for line in get_input_lines('/Users/rcurtis/Workspace/AdventOfCode/2016/day04.txt')]

    print(f'Part 1: {part1(rooms)}')
    print(f'Part 2: {part2(rooms)}')

if __name__ == '__main__':
    main()