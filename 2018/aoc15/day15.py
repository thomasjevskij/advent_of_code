from collections import deque
from itertools import chain

def parse_input(filename=0):
    with open(filename) as f:
        # (y, x) gets sorted correctly as reading order
        grid = {
            (y, x): c for y, line in enumerate(f.readlines()) for x, c in enumerate(line.strip())
        }
    for pos in grid:
        if grid[pos] not in '.#':
            grid[pos] += '200'
    grid['E'] = sum(grid[pos].startswith('E') for pos in grid)
    grid['G'] = sum(grid[pos].startswith('G') for pos in grid if isinstance(pos, tuple))
    return grid

# UP, LEFT, RIGHT, DOWN - READING ORDER
DIFFS = [(-1, 0), (0, -1), (0, 1), (1, 0)]
ENEMIES = {'E': 'G', 'G': 'E'}

def get_neighbors(pos):
    y, x = pos
    yield from [
        (y + dx, x + dy) for dx, dy in DIFFS
    ]

def shortest_path(grid, start, target):
    q = deque()
    visited = set()
    paths = []
    q.append((start, ()))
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
    # This should pick the correct path according to reading order if there are several
    return min(paths, key=lambda x: x[0], default=None)

def hit_enemy(grid, pos):
    enemy = grid[pos]
    hp = int(enemy[1:]) - 3
    if hp <= 0:
        grid[pos] = '.'
        grid[enemy[0]] -= 1
    else:
        grid[pos] = f'{enemy[0]}{hp:03}'

def take_turn(grid, unit):
    # NOP if unit was killed before we got to it
    if grid[unit] == '.':
        return

    enemy_type = ENEMIES[grid[unit][0]]
    # Are we standing next to an enemy? If so, hit them and return
    # Conditions to sort by:
    # 1. HP of target
    # 2. Reading order of target position
    target = min(
        filter(lambda x: grid[x].startswith(enemy_type), get_neighbors(unit)),
        key=lambda x: (int(grid[x][1:]), x), default=None
    )
    if target:
        hit_enemy(grid, target)
        return

    # This would look so good with a functional pipe operator type thing
    # Trying to use puzzle description terminology
    targets = [pos for pos in grid if isinstance(pos, tuple) and grid[pos].startswith(enemy_type)]
    in_range = chain.from_iterable(filter(lambda x: grid[x] == '.', get_neighbors(t)) for t in targets)

    # Conditions to sort by:
    # 1. Shortest path to reachable target position (len(x))
    # 2. Reading order of reachable target position (x[-1])
    # 3. Reading order of starting step (already filtered out in shortest_path() call)
    chosen_path = min(
        (path for pos in in_range if (path := shortest_path(grid, unit, pos))),
        key=lambda x: (len(x), x[-1]), default=None
    )
    if not chosen_path:
        return

    chosen_step = chosen_path[0]
    # Make the move
    grid[unit], grid[chosen_step] = grid[chosen_step], grid[unit]
    unit = chosen_step

    # After moving we also check if we're next to an enemy. If so, attack
    target = min(
        filter(lambda x: grid[x].startswith(enemy_type), get_neighbors(unit)),
        key=lambda x: (int(grid[x][1:]), x), default=None
    )
    if target:
        hit_enemy(grid, target)

def print_grid(grid):
    xmax = max(pos[1] for pos in grid if isinstance(pos, tuple)) + 1
    ymax = max(pos[0] for pos in grid if isinstance(pos, tuple)) + 1
    for y in range(ymax):
        s = ''
        units = []
        for x in range(xmax):
            s += grid[y, x][0]
            if grid[y, x] not in '.#':
                units.append(grid[y, x])
        print(s + f'   {", ".join(units)}')
    print('')

def p1(grid):
    i = 0
    print_grid(grid)
    while grid['E'] > 0 and grid['G'] > 0:
        unit_list = sorted(
            (pos for pos in grid if isinstance(pos, tuple) and grid[pos] not in '.#')
        )
        for idx, unit in enumerate(unit_list):
            take_turn(grid, unit)
            # If the last enemy is killed before the round is over, this round doesn't count
            if (grid['E'] == 0 or grid['G'] == 0) and idx < len(unit_list) - 1:
                i -= 1
                break
        i += 1
    print_grid(grid)
    hp_pool = sum(
        int(grid[pos][1:]) for pos in grid if isinstance(pos, tuple) and grid[pos] not in '.#'
    )
    print(f'Combat ends with {i} full rounds')
    print(f'{"Goblins" if grid["E"] == 0 else "Elves"} win with {hp_pool} total hit points left')
    print(f'Outcome: {i} * {hp_pool} = {i * hp_pool}')

def p2(lines):
    print('Not done yet.')

puzzle_input = parse_input()

p1(puzzle_input.copy())
p2(puzzle_input.copy())
