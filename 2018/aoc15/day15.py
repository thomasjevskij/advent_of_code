from collections import deque
from itertools import chain

def parse_input(filename=0):
    with open(filename) as f:
        grid = {
            (x, y): c for y, line in enumerate(f.readlines()) for x, c in enumerate(line.strip())
        }
    for pos in grid:
        if grid[pos] not in '.#':
            grid[pos] += '200'
    return grid

# UP, LEFT, RIGHT, DOWN - READING ORDER
DIFFS = [(0, -1), (-1, 0), (1, 0), (0, 1)]
ENEMIES = {'E': 'G', 'G': 'E'}

def get_neighbors(pos):
    x, y = pos
    return [
        (x + dx, y + dy) for dx, dy in DIFFS
    ]

def reading_order(x):
    return x[::-1]

def shortest_paths(grid, start, target):
    q = deque()
    visited = set()
    paths = []
    q.append((start, (start,)))
    visited.add(start)
    while q:
        pos, path = q.popleft()
        if pos == target:
            paths.append(path)
        for n in get_neighbors(pos):
            if paths and len(path) + 1 > len(paths[0]):
                continue
            if grid[n] == '.' and n not in visited:
                q.append((n, (path + (n,))))
                visited.add(n)
    return paths

def shortest_path_length(grid, start, target):
    q = deque()
    visited = set()
    q.append((start, 0))
    visited.add(start)
    while q:
        pos, dist = q.popleft()
        if pos == target:
            return dist
        for n in get_neighbors(pos):
            if grid[n] == '.' and n not in visited:
                q.append((n, dist + 1))
                visited.add(n)

def mdist(p1, p2):
    return sum(abs(x1-x2) for x1, x2 in zip(p1, p2))

def hit_enemy(grid, pos):
    enemy = grid[pos]
    hp = int(enemy[1:]) - 3
    if hp <= 0:
        grid[pos] = '.'
    else:
        grid[pos] = f'{enemy[0]}{hp:03}'

def take_turn(grid, unit):
    if grid[unit] == '.':
        return True
    enemy_type = ENEMIES[grid[unit][0]]
    # Are we standing next to an enemy? If so, hit them and return
    enemies = sorted(
        filter(lambda x: grid[x].startswith(enemy_type), get_neighbors(unit)),
        key=lambda x: (int(grid[x][1:]), x[1], x[0])
    )
    if enemies:
        hit_enemy(grid, enemies[0])
        return True

    enemies = [pos for pos in grid if grid[pos].startswith(enemy_type)]
    if not enemies:
        return False
    # Get "in range" positions
    in_range = []
    for e in enemies:
        in_range.extend(
            filter(lambda x: grid[x] == '.', get_neighbors(e))
        )
    # reduce to just reachable positions
    # if we sort this correctly (mdist, x[1], x[0]) we should be able to just get the minimum
    # no filtering necessary
    reachable = sorted(
        ((dist, pos) for pos in in_range if (dist := shortest_path_length(grid, unit, pos))),
        key=lambda x: (x[0], x[1][::-1])
    )
    if not reachable:
        return True

    target_enemy = reachable[0][1]
    # If several shortest paths, pick the one according to reading order
    next_step = min((x[1] for x in shortest_paths(grid, unit, target_enemy)), key=reading_order)
    # Move
    grid[unit], grid[next_step] = grid[next_step], grid[unit]
    unit = next_step

    # After moving we attack
    enemies = sorted(
        filter(lambda x: grid[x].startswith(enemy_type), get_neighbors(unit)),
        key=lambda x: (int(grid[x][1:]), x[1], x[0])
    )
    if enemies:
        hit_enemy(grid, enemies[0])
    return True

def print_grid(grid):
    xmax = max(x for x, _ in grid) + 1
    ymax = max(y for _, y in grid) + 1
    for y in range(ymax):
        s = ''
        units = []
        for x in range(xmax):
            s += grid[x, y][0]
            if grid[x, y] not in '.#':
                units.append(grid[x, y])
        print(s + f'   {", ".join(units)}')
    print('')

def p1(grid):
    i = 0
    print_grid(grid)

    while any(grid[pos].startswith('E') for pos in grid) and any(grid[pos].startswith('G') for pos in grid):
    # while True:
    # for i in range(3):
        unit_list = sorted(
            (pos for pos in grid if grid[pos] not in '.#'),
            key=reading_order
        )
        for unit in unit_list:
            # if grid[unit] == '.':
            #     continue
            if not take_turn(grid, unit):
                i -= 1
                break
        # if i >= 15:
        # print(f'After {i + 1} rounds:')
        # print_grid(grid)
        # if not (any(grid[pos].startswith('E') for pos in grid) and any(grid[pos].startswith('G') for pos in grid)):
        #     break
        i += 1
        # print(f'After {i+1} rounds:')
    print_grid(grid)
    # print(i, [grid[pos] for pos in grid if grid[pos] not in '.#'])
    hp_pool = sum(
        int(grid[pos][1:]) for pos in grid if grid[pos] not in '.#'
    )
    print(f'Combat ends with {i} full rounds')
    print(f'Some team wins with {hp_pool} total hit points left')
    print(f'Outcome: {i} * {hp_pool} = {i * hp_pool}')
    # print(hp_pool * i)

def p2(lines):
    print('Not done yet.')

puzzle_input = parse_input()

p1(puzzle_input.copy())
p2(puzzle_input.copy())
