from common import get_input_lines, ints, DIRS4
from collections import defaultdict
import sys
sys.setrecursionlimit(2_000)

def manhattan_distance(a: tuple[int, int], b: tuple[int, int]) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def build_graph(adjacency: dict[int, set[int]]):
    positions: dict[int, tuple[int, int]] = {}
    node_at: dict[tuple[int, int], int] = {}

    def place(node:int, position:tuple[int, int]) -> None:
        positions[node] = position
        node_at[position] = node

    def remove(node:int) -> None:
        position = positions.pop(node)
        del node_at[position]

    def valid_positions(node:int) -> list[tuple[int,int]]:
        placed_neighbors = [n for n in adjacency[node] if n in positions]
        anchor_x, anchor_y = positions[placed_neighbors[0]]

        valid_positions = []
        for step_x, step_y in DIRS4:
            candidate = (anchor_x + step_x, anchor_y + step_y)
            if candidate in node_at:
                continue

            touches_unconnected = False
            for look_x, look_y in DIRS4:
                adjacent_cell = (candidate[0] + look_x, candidate[1] + look_y)
                occupant = node_at.get(adjacent_cell)
                if occupant is not None and occupant not in adjacency[node]:
                    touches_unconnected = True
                    break
            if touches_unconnected:
                continue

            if all(manhattan_distance(positions[neighbor], candidate) == 1 for neighbor in placed_neighbors):
                valid_positions.append(candidate)
        return valid_positions

    def search():
        frontier = {
            neighbor
            for placed_node in positions
            for neighbor in adjacency[placed_node]
            if neighbor not in positions
        }
        if not frontier:
            yield dict(positions)
            return
        
        best_node, best_options = None, None
        for node in frontier:
            options = valid_positions(node)
            if best_options is None or len(options) < len(best_options):
                best_node, best_options = node, options
                if len(options) <= 1:
                    break  # forced move or dead end: nothing beats this
        most_constrained = best_node

        for position in best_options:
            place(most_constrained, position)
            yield from search()
            remove(most_constrained)

    start = next(iter(adjacency))
    place(start, (0, 0))
    first_neighbor = next(iter(adjacency[start]))
    place(first_neighbor, (0, 1))

    yield from search()

def part1(positions:dict[int, tuple[int, int]]) -> int:
    all_x = [x for x, _ in positions.values()]
    all_y = [y for _, y in positions.values()]
    center_x = (min(all_x) + max(all_x)) // 2
    center_y = (min(all_y) + max(all_y)) // 2

    node_at_position = {position: node for node, position in positions.items()}
    return node_at_position.get((center_x, center_y))

ORIENTATIONS = [
    lambda x, y: ( x,  y),   # identity
    lambda x, y: (-y,  x),   # rotate 90°
    lambda x, y: (-x, -y),   # rotate 180°
    lambda x, y: ( y, -x),   # rotate 270°
    lambda x, y: (-x,  y),   # mirror left-right
    lambda x, y: ( x, -y),   # mirror top-bottom
    lambda x, y: ( y,  x),   # mirror on the main diagonal
    lambda x, y: (-y, -x),   # mirror on the other diagonal
]

def part2(positions:dict[int, tuple[int, int]]) -> int:
    fixed = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    
    anchor, (anchor_x, anchor_y) = next(iter(fixed.items()))
    for orient in ORIENTATIONS:
        ox, oy = orient(*positions[anchor])
        shift_x, shift_y = anchor_x - ox, anchor_y - oy

        def transform(node):
            x, y = orient(*positions[node])
            return (x + shift_x, y + shift_y)

        if all(transform(node) == coords for node, coords in fixed.items()):
            return transform(2026)

def parse(lines:list[str]) -> dict[int, set[int]]:
    adjacency = defaultdict(set)
    for line in lines:
        node, *neighbors = ints(line, False)
        adjacency[node].update(neighbors)
        for neighbor in neighbors:
            adjacency[neighbor].add(node)
    return dict(adjacency)

def main():
    adjacency = parse(get_input_lines('day06.txt'))
    positions = next(build_graph(adjacency))

    print(f'Part 1: {part1(positions)}')
    print(f'Part 2: {part2(positions)}')

if __name__ == '__main__':
    main()