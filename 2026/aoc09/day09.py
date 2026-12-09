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

def replace(grid, p):
    down = (p[0], p[1] + 1)
    up = (p[0], p[1] - 1)
    left = (p[0] - 1, p[1])
    right = (p[0] + 1, p[1])
    # Let's just go through all the possible cases
    neighbors = (down, up, left, right)
    if sum(grid[n] == '.' for n in neighbors) >= 3:
        return False
    #First the corner cases
    #Top left (F)
    if (grid[up] in '#LJ-' and grid[left] in '#7J|') or (grid[down] in 'LJ|' and grid[right] in '7J-'):
        grid[p] = 'F'
        return True
    # Top right (7)
    if (grid[up] in '#LJ-' and grid[right] in '#LF|') or (grid[left] in 'FL-' and grid[down] in 'LJ|'):
        grid[p] = '7'
        return True
    # Bottom left (L)
    if (grid[left] in '#7J|' and grid[down] in '#F7-') or (grid[right] in '7J-' and grid[up] in 'F7|'):
        grid[p] = 'L'
        return True
    # Bottom right (J)
    if (grid[down] in '#F7-' and grid[right] in '#FL|') or (grid[up] in 'F7|' and grid[left] in 'FL-'):
        grid[p] = 'J'
        return True
    # Horizontal (-)
    if (grid[up] in '#JL-' and grid[down] in '#F7-') or (grid[left] in 'FL-' and grid[right] in 'J7-'):
        grid[p] = '-'
        return True
    # Vertical (|)
    if (grid[left] in '#7J|' and grid[right] in '#FL|') or (grid[up] in 'F7|' and grid[down] in 'JL|'):
        grid[p] = '|'
        return True
    # Not replaceable
    return False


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

    return grid

def p2(grid):
    '''find longest path between two nodes. But how to pick the nodes?
    
    And then translate that path to components
    '''
    # print_grid(grid)
    print(sum(grid[p] == '.' for p in grid))

# Blueprint from google for the longest path
# def find_longest_simple_path(graph, start, target):
#   best_len = float("-inf")
#   best_path = []

#   def dfs(current, visited, current_path, current_len):
#     nonlocal best_len, best_path

#     if current == target:
#       if current_len > best_len:
#         best_len = current_len
#         best_path = list(current_path)
#       return

#     for neighbor, weight in graph.get(current, []):
#       if neighbor not in visited:
#         visited.add(neighbor)
#         current_path.append(neighbor)

#         dfs(neighbor, visited, current_path, current_len + weight)

#         # Backtrack
#         current_path.pop()
#         visited.remove(neighbor)

#   # Initialize search from start node
#   dfs(start, {start}, [start], 0)
#   return best_path, best_len

puzzle_input = parse_input()

p1(puzzle_input)
p2(puzzle_input)
