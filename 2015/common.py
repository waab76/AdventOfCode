import heapq
from itertools import count
from typing import Callable, Hashable

def get_input_lines(filename:str) -> list:
    input = open(filename, 'r')
    return [line.strip() for line in input.readlines()]

def get_input_lines_as_grid(filename:str) -> list:
    input = open(filename, 'r')
    return [list(line.strip()) for line in input.readlines()]

def grid_get(grid:list, row: int, col: int, default:str='.') -> str:
    if row < 0 or col < 0:
        return default
    try:
        return grid[row][col]
    except IndexError:
        return default

def print_grid(grid:list):
    for row in grid:
        print(''.join(row))

def dijkstra(start:Hashable, next_states:Callable) -> dict:
    """Lowest cost from start to every reachable state. next_states(state) yields (neighbor, cost)."""
    dist = {start: 0}
    tiebreak = count()
    heap = [(0, next(tiebreak), start)]
    while heap:
        cost, _, state = heapq.heappop(heap)
        if cost > dist[state]:
            continue
        for nxt, step in next_states(state):
            new_cost = cost + step
            if nxt not in dist or new_cost < dist[nxt]:
                dist[nxt] = new_cost
                heapq.heappush(heap, (new_cost, next(tiebreak), nxt))
    return dist