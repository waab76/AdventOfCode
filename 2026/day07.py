from common import get_input_lines
import re

COORD = r'(-?\d+),\+?(-?\d+)'

class Location:
    id:str = ''
    coords:tuple[int,int] = None
    between:tuple[str,str] = None
    offset:tuple[str,tuple[int,int]] = None

    def __init__(self, loc_text:str):
        self.id = loc_text.split()[0]
        if 'is at' in loc_text:
            match = re.search(COORD, loc_text)
            self.coords = (int(match.group(1)), int(match.group(2)))
        elif 'from' in loc_text:
            match = re.search(COORD, loc_text)
            self.offset = (loc_text.split()[4], (int(match.group(1)), int(match.group(2))))
        elif 'is between' in loc_text:
            self.between = (loc_text.split()[3], loc_text.split()[5])
        else:
            raise ValueError(loc_text)

def resolve_location(id:str, locations:dict[str,Location]) -> tuple[int,int]:
    loc = locations[id]
    if not loc.coords:
        if loc.between:
            point_a, point_b = resolve_location(loc.between[0], locations), resolve_location(loc.between[1], locations)
            loc.coords = ((point_a[0] + point_b[0]) // 2, (point_a[1] + point_b[1]) // 2)
        elif loc.offset:
            anchor_coords, offset = resolve_location(loc.offset[0], locations), loc.offset[1]
            loc.coords = (anchor_coords[0] + offset[0], anchor_coords[1] + offset[1])
        else:
            raise ValueError(id)
    return loc.coords
        

def part1(locations:dict[str,Location]) -> tuple[int,int]:
    return resolve_location('SHOVEL', locations)

def part2() -> int:
    return 0

def main():
    locations = {line.split()[0]:Location(line) for line in get_input_lines('day07.txt')}
    print(f'Part 1: {part1(locations)}')
    print(f'Part 2: {part2()}')

if __name__ == '__main__':
    main()