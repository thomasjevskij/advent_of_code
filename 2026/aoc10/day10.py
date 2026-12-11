from collections import deque
from functools import reduce
from operator import mul
import heapq

def parse_input(filename=0):
    with open(filename) as f:
        grids = tuple(
            {(x, y): c for y, line in enumerate(grid.split('\n'))
             for x, c in enumerate(line.strip())
             if c != '#'}
            for grid in f.read().split('\n\n')
        )
    return grids

def get_neighbors(p):
    x, y = p
    return (x + 1, y), (x, y + 1), (x - 1, y), (x, y - 1)

def move(grid, robots, d):
    dx, dy = d
    robots = tuple(
        (x, y) if (x + dx, y + dy) not in grid else (x + dx, y + dy) for (x, y) in robots
    )
    return robots

def bfs(grid, start):
    q = deque()
    visited = set()
    q.append((start, 0))
    visited.add(start)
    while q:
        v, dist = q.popleft()
        if grid[v] == 'S':
            return dist
        for n in filter(lambda x: x in grid and x not in visited, get_neighbors(v)):
            q.append((n, dist + 1))
            visited.add(n)
    return 0

def a_star(grid, start, heuristic):
    heap = [
        (max(heuristic[robot] for robot in start), 0, start)
    ]
    visited = {start: 0}
    DIRS = get_neighbors((0, 0))
    while heap:
        _, dist, robots = heapq.heappop(heap)
        new_dist = dist + 1
        if all(grid[robot] == 'S' for robot in robots):
            return dist
        for neighbor in filter(
                lambda x: x not in visited or visited[x] > new_dist,
                map(lambda x: move(grid, robots, x), DIRS)
            ):
            heapq.heappush(
                heap,
                (max(heuristic[n] for n in neighbor) + new_dist, new_dist, neighbor)
            )
            visited[neighbor] = dist + 1
    return 0

def p1(grids):
    print(
        reduce(
            mul,
            (sum(bfs(g, r) for r in g if g[r] == '@') for g in grids)
        )
    )

def p2(grids):
    # Functional programming is beautiful in Python
    print(
        reduce(
            mul,
            (a_star(
                grid,
                tuple(robot for robot in grid if grid[robot] == '@'),
                {point: bfs(grid, point) for point in grid}
            ) for grid in grids)
        )
    )

puzzle_input = parse_input()

p1(puzzle_input)
p2(puzzle_input)
