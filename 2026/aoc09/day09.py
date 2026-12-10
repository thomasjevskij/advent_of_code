import re

def parse_input(filename=0):
    with open(filename) as f:
        grid = {
            (x, y): c for y, line in enumerate(f.readlines()) for x, c in enumerate(line.strip())
        }
    width = max(x for x, _ in grid) + 1
    height = max(y for _, y in grid) + 1
    for x in range(-1, width + 1):
        grid[(x, -1)] = grid[(x, height)] = '#'
    for y in range(-1, height + 1):
        grid[(-1, y)] = grid[(width, y)] = '#'

    return grid

def replace(grid, point, no_loops=False):
    # Make list of four strings ordered [up, right, down, left]
    # String values are # (blocked), A (admits) and '.' (empty)
    # If no_loops (part 2), will also check if a neighbor is the exit to
    # the entrance in another neighbor.
    neighbors = get_neighbors(point)
    candidates = [grid[n] for n in neighbors]
    candidates[0] = re.sub(r'[\|F7]', 'A', candidates[0])
    candidates[1] = re.sub(r'[\-7J]', 'A', candidates[1])
    candidates[2] = re.sub(r'[\|LJ]', 'A', candidates[2])
    candidates[3] = re.sub(r'[\-FL]', 'A', candidates[3])
    
    candidates[0] = re.sub(r'[\-JL]', '#', candidates[0])
    candidates[1] = re.sub(r'[\|FL]', '#', candidates[1])
    candidates[2] = re.sub(r'[\-F7]', '#', candidates[2])
    candidates[3] = re.sub(r'[\|J7]', '#', candidates[3])

    # This is for part two. Check if a neighbor is the exit of the circuit
    # that starts at another neighbor. In that case, block that neighbor
    if no_loops and candidates.count('A') == 1 and candidates.count('.') == 2:
        circuit_in = neighbors[candidates.index('A')]
        direction = tuple(x2 - x1 for x1, x2 in zip(point, circuit_in))
        circuit_out = walk(grid, circuit_in, direction)
        if circuit_out in neighbors:
            candidates[neighbors.index(circuit_out)] = '#'

    new_c = '.'
    match candidates:
        case stats if stats.count('#') >= 3 or stats.count('A') >= 3:
            return False
        # up and right blocked, or left and down admits: 7
        case ['#', '#', _, _] | [_, _, 'A', 'A']:
            new_c = '7'
        # right and down blocked, or up and left admits: J
        case [_, '#', '#', _] | ['A', _, _, 'A']:
            new_c = 'J'
        # left and down blocked, or up and right admits: L
        case [_, _, '#', '#'] | ['A', 'A', _, _]:
            new_c = 'L'
        # up and left blocked, or right and down admits: F
        case ['#', _, _, '#'] | [_, 'A', 'A', _]:
            new_c = 'F'
        # up and down blocked, or right and left admits: -
        case ['#', _, '#', _] | [_, 'A', _, 'A']:
            new_c = '-'
        # right and left blocked, or up and down admits: |
        case [_, '#', _, '#'] | ['A', _, 'A', _]:
            new_c = '|'
    
    grid[point] = new_c
    return new_c != '.'

def get_neighbors(point):
    # Returns up, right, down, left
    x, y = point
    return [(x, y - 1), (x + 1, y), (x, y + 1), (x - 1, y)]

def walk(grid, start, direction):
    # Walk through circuitry until you come to a '.'
    cur = start
    dx, dy = direction
    while grid[cur] != '.':
        x, y = cur
        if grid[cur] in '7L':
            dx, dy = dy, dx
        if grid[cur] in 'FJ':
            dx, dy = -dy, -dx
        cur = (x + dx, y + dy)
    return cur

scores = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    '#': 0,
    '.': 0
}

def p1_2(grid):
    for no_loops in (False, True):
        while sum(replace(grid, p, no_loops) for p in grid if grid[p] == '.') > 0:
            continue
        print(sum((1 + 1000 * x + y) * scores[grid[(x, y)]] for x, y in grid))

grid = parse_input()

p1_2(grid)
