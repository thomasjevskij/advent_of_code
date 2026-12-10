#%%
from collections import deque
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

def get_candidate(grid, p, no_loops=False):
    # Return a list of four strings ordered [up, right, down, left]
    # String values are # (blocked), A (admits) and '.' (empty)
    # If no_loops (part 2), will also check if a neighbor is the exit to
    # the entrance in another neighbor
    neighbors = up, right, down, left = get_neighbors(p)
    candidates = [grid[n] for n in neighbors]
    candidates[0] = re.sub(r'[\|F7]', 'A', candidates[0])
    candidates[1] = re.sub(r'[\-7J]', 'A', candidates[1])
    candidates[2] = re.sub(r'[\|LJ]', 'A', candidates[2])
    candidates[3] = re.sub(r'[\-FL]', 'A', candidates[3])
    
    candidates[0] = re.sub(r'[\-JL]', '#', candidates[0])
    candidates[1] = re.sub(r'[\|FL]', '#', candidates[1])
    candidates[2] = re.sub(r'[\-F7]', '#', candidates[2])
    candidates[3] = re.sub(r'[\|J7]', '#', candidates[3])

    # Add loop avoiding logic here

    match candidates:
        case stats if stats.count('#') >= 3 or stats.count('A') >= 3:
            return ''
        # up and right blocked, or left and down admits: 7
        case ['#', '#', _, _] | [_, _, 'A', 'A']:
            return '7'
        # right and down blocked, or up and left admits: J
        case [_, '#', '#', _] | ['A', _, _, 'A']:
            return 'J'
        # left and down blocked, or up and right admits: L
        case [_, _, '#', '#'] | ['A', 'A', _, _]:
            return 'L'
        # up and left blocked, or right and down admits: F
        case ['#', _, _, '#'] | [_, 'A', 'A', _]:
            return 'F'
        # up and down blocked, or right and left admits: -
        case ['#', _, '#', _] | [_, 'A', _, 'A']:
            return '-'
        # right and left blocked, or up and down admits: |
        case [_, '#', _, '#'] | ['A', _, 'A', _]:
            return '|'
    return ''

def replace(grid, p):
    c = get_candidate(grid, p)
    if c:
        grid[p] = c
        return True
    return False
    # Let's just go through all the possible cases
    # neighbors = get_neighbors(p)
    # up, right, down, left = neighbors
    # #First the corner cases
    # #Top left (F)
    # if (grid[up] in '#LJ-' and grid[left] in '#7J|') or (grid[down] in 'LJ|' and grid[right] in '7J-'):
    #     grid[p] = 'F'
    #     return True
    # # Top right (7)
    # if (grid[up] in '#LJ-' and grid[right] in '#LF|') or (grid[left] in 'FL-' and grid[down] in 'LJ|'):
    #     grid[p] = '7'
    #     return True
    # # Bottom left (L)
    # if (grid[left] in '#7J|' and grid[down] in '#F7-') or (grid[right] in '7J-' and grid[up] in 'F7|'):
    #     grid[p] = 'L'
    #     return True
    # # Bottom right (J)
    # if (grid[down] in '#F7-' and grid[right] in '#FL|') or (grid[up] in 'F7|' and grid[left] in 'FL-'):
    #     grid[p] = 'J'
    #     return True
    # # Horizontal (-)
    # if (grid[up] in '#JL-' and grid[down] in '#F7-') or (grid[left] in 'FL-' and grid[right] in 'J7-'):
    #     grid[p] = '-'
    #     return True
    # # Vertical (|)
    # if (grid[left] in '#7J|' and grid[right] in '#FL|') or (grid[up] in 'F7|' and grid[down] in 'JL|'):
    #     grid[p] = '|'
    #     return True
    # # Not replaceable
    # return False

def special_replace(grid):
    '''Look for all points with two . neighbors and one valid circuit neighbor.
    For each such point, find the valid circuit and make a walk. If the walk exit
    is a neighbor, that point can be excluded for connecting.
    '''
    record = {'up': 0, 'right': 0, 'down': 0, 'left': 0}
    for p in grid:
        if grid[p] != '.':
            continue
        neighbors = get_neighbors(p)
        candidates = {n for n in neighbors if grid[n] == '.'}
        if len(candidates) < 2:
            continue
        up, right, down, left = neighbors
        
        # print(p, candidates)
        # Check one neighbor at a time for a valid circuit
        if grid[up] in '|7F':
            exit = walk(grid, up, (0, -1))
            candidates -= {up, exit}
            if len(candidates) == 1:
                record['up'] += 1
                valid = candidates.pop()
                if valid == left:
                    grid[p] = 'J'
                elif valid == down:
                    grid[p] = '|'
                elif valid == right:
                    grid[p] = 'L'
        elif grid[right] in '-7J':
            exit = walk(grid, right, (1, 0))
            candidates -= {right, exit}
            if len(candidates) == 1:
                record['right'] += 1
                valid = candidates.pop()
                if valid == down:
                    grid[p] = 'F'
                elif valid == left:
                    grid[p] = '-'
                elif valid == up:
                    grid[p] = 'L'
        elif grid[down] in '|JL':
            exit = walk(grid, down, (0, 1))
            candidates -= {down, exit}
            if len(candidates) == 1:
                record['down'] += 1
                valid = candidates.pop()
                if valid == left:
                    grid[p] = '7'
                elif valid == up:
                    grid[p] = '|'
                elif valid == right:
                    grid[p] = 'F'
        elif grid[left] in '-FL':
            exit = walk(grid, left, (-1, 0))
            candidates -= {left, exit}
            if len(candidates) == 1:
                record['left'] += 1
                valid = candidates.pop()
                # print(p, valid, up, right, down)
                if valid == up:
                    grid[p] = 'J'
                elif valid == right:
                    grid[p] = '-'
                elif valid == down:
                    grid[p] = '7'
                    
    print(record)


def get_neighbors(p):
    # Returns up, right, down, left
    x, y = p
    return [(x, y - 1), (x + 1, y), (x, y + 1), (x - 1, y)]

def walk(grid, start, d):
    cur = start
    # steps = 0
    while grid[cur] != '.':
        x, y = cur
        dx, dy = d
        if grid[cur] in '7L':
            d = (dy, dx)
        if grid[cur] in 'FJ':
            d = (-dy, -dx)
        cur = (x + d[0], y + d[1])
        # steps += 1
        # if cur == start:
        #     break
    # print(steps)
    return cur


def print_grid(grid):
    max_x = max(x for x, _ in grid)
    max_y = max(y for _, y in grid)
    for y in range(max_y):
        c = ''
        for x in range(max_x):
            c += grid[(x, y)]
        print(c)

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

def p1(grid):
    while True:
        points = (k for k in grid if grid[k] == '.')
        if sum(replace(grid, p) for p in points) == 0:
            break
    print(sum((1 + 1000 * x + y) * scores[grid[(x, y)]] for x, y in grid))

def p2(grid):
    '''find longest path between two nodes. But how to pick the nodes?
    optimization: contract all the connected nodes. Tricky. Essentially only
    FLJ7-| nodes with one (not two) valid . neighbor should be considered for this.
    Or.... make the graph of only . nodes. All . nodes are connected already! So
    make a graph whose nodes are the coordinates. For every coordinate, check its
    neighbors. If neighbor is a ., easy, just add as neighbor. If it's a valid
    FLJ7-|, walk through it.
    
    And then translate that path to components. This might be tricky
    '''
    while True:
        special_replace(grid)
        c = 0
        for p in grid:
            if grid[p] == '.':
                c += int(replace(grid, p))
        if c == 0:
            break
    # print_grid(grid)
    print(sum((1 + 1000 * x + y) * scores[grid[(x, y)]] for x, y in grid))
    print(sum(grid[p] == '.' for p in grid))
    # print_grid(grid)
    # p = walk(grid, (0, 0), (0, 1))
    # print(p)
    # 8741208064 is too low
#%%
puzzle_input = parse_input()

p1(puzzle_input)
p2(puzzle_input)
