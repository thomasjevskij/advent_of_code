from collections import deque
from itertools import chain
from dataclasses import dataclass
from copy import deepcopy

@dataclass
class Unit:
    pos: tuple[int, int]
    hp: int
    team: str

def parse_input(filename=0):
    with open(filename) as f:
        # (y, x) gets sorted correctly as reading order
        grid = {
            (y, x): c for y, line in enumerate(f.readlines()) for x, c in enumerate(line.strip())
        }
    units = [
        Unit(pos, 200, grid[pos]) for pos in grid if grid[pos] not in '.#'
    ]
    for pos in grid:
        if grid[pos] not in '.#':
            grid[pos] = '.'

    return grid, sorted(units, key=lambda u: u.pos)

def get_neighbors(pos):
    y, x = pos
    yield from (
        (y + dx, x + dy) for dx, dy in [(-1, 0), (0, -1), (0, 1), (1, 0)]
    )

def shortest_path(grid, start, target, occupied):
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
            if paths and len(path) >= len(paths[0]):
                continue
            if grid[n] == '.' and n not in visited | occupied:
                q.append((n, (path + (n,))))
                visited.add(n)
    # This should pick the correct path according to reading order if there are several
    return min(paths, key=lambda x: x[0], default=None)

def take_turn(grid, unit, units, damage={'G': 3, 'E': 3}):
    # NOP if unit was killed before we got to it
    if unit.hp <= 0:
        return

    enemy_type = ({'E', 'G'} - {unit.team}).pop()
    enemies = [u for u in units if u.team == enemy_type]
    # Are we standing next to an enemy? If so, hit them and return
    # Conditions to sort by:
    # 1. HP of target
    # 2. Reading order of target position
    neighbors = set(get_neighbors(unit.pos))
    target = min(
        (e for e in enemies if e.pos in neighbors),
        key=lambda x: (x.hp, x.pos), default=None
    )
    if target:
        target.hp -= damage[unit.team]
        return

    # This would look so good with a functional pipe operator type thing
    occupied = frozenset(u.pos for u in units)
    in_range = chain.from_iterable(filter(lambda x: grid[x] == '.' and x not in occupied,
                                          get_neighbors(e.pos)) for e in enemies)

    # Conditions to sort by:
    # 1. Shortest path to reachable target position (len(x))
    # 2. Reading order of reachable target position (x[-1])
    # 3. Reading order of starting step (already filtered out in shortest_path() call)
    chosen_path = min(
        (path for pos in in_range if (path := shortest_path(grid, unit.pos, pos, occupied))),
        key=lambda x: (len(x), x[-1]), default=None
    )
    if not chosen_path:
        return

    chosen_step = chosen_path[0]
    # Make the move
    unit.pos = chosen_step

    # After moving we also check if we're next to an enemy. If so, attack
    target = min(
        (e for e in enemies if e.pos in get_neighbors(unit.pos)),
        key=lambda x: (x.hp, x.pos), default=None
    )
    if target:
        target.hp -= damage[unit.team]

def print_grid(grid, units):
    xmax = max(pos[1] for pos in grid if isinstance(pos, tuple)) + 1
    ymax = max(pos[0] for pos in grid if isinstance(pos, tuple)) + 1
    for y in range(ymax):
        s = ''
        for x in range(xmax):
            u = [unit.team for unit in units if unit.pos == (y, x)]
            if u:
                s += u.pop()
            else:
                s += grid[y, x]
        row_units = sorted((unit for unit in units if unit.pos[0] == y), key=lambda u: u.pos)
        print(s + f'   {", ".join(f"{u.team}({u.hp})" for u in row_units)}')
    print('')

def simulate_battle(grid, units, elf_damage):
    damage = {'G': 3, 'E': elf_damage}
    i = 0
    start_nelves = nelves = len([unit for unit in units if unit.team == 'E'])
    ngoblins = len([unit for unit in units if unit.team == 'G'])
    while nelves > 0 and ngoblins > 0:
        for idx, unit in enumerate(units):
            take_turn(grid, unit, [u for u in units if u.hp > 0], damage)
            nelves = len([u for u in units if u.team == 'E' and u.hp > 0])
            ngoblins = len([u for u in units if u.team == 'G' and u.hp > 0])
            # If the last enemy is killed before the round is over, this round doesn't count
            if (nelves == 0 or ngoblins == 0) and idx < len(units) - 1:
                i -= 1
                break
            if nelves < start_nelves and elf_damage > 3:
                print(f'With {elf_damage} damage, an elf still dies, early exit')
                return nelves, ngoblins
        i += 1
        units = sorted((u for u in units if u.hp > 0), key=lambda u: u.pos)

    hp_pool = sum(u.hp for u in units)
    print(f'Combat ends with {i} full rounds and elves dealing {elf_damage} damage')
    print(f'{"Goblins" if nelves == 0 else "Elves"} win with {hp_pool} total hit points left')
    print(f'Outcome: {i} * {hp_pool} = {i * hp_pool}')

    return nelves, ngoblins

def p1(grid, units):
    simulate_battle(grid, deepcopy(units), 3)

def p2(grid, units):
    L = damage = 4
    nelves = len([u for u in units if u.team == 'E'])
    while True:
        nsurvivors, _ = simulate_battle(grid, deepcopy(units), damage)
        if nsurvivors != nelves:
            damage *= 2
        else:
            break
    R = damage
    while L <= R:
        damage = L + (R - L) // 2
        nsurvivors, _ = simulate_battle(grid, deepcopy(units), damage)
        if nsurvivors != nelves:
            L = damage + 1
        else:
            R = damage - 1
    # We might end up one below for some god forsaken reason
    print(damage if nsurvivors == nelves else damage + 1)

grid, units = parse_input()

p1(grid, units)
p2(grid, units)
