from collections import deque
from itertools import combinations

def parse_input(filename=0):
    with open(filename) as f:
        rooms = f.read().split('\n' * 3)
    recursive = {}
    mundane = {}
    for room in rooms:
        desc, rec, mun = room.split('\n' * 2)
        id = desc.split('"')[1]
        recursive[id] = {(x, y): c for y, line in enumerate(rec.split('\n')) for x, c in enumerate(line)}
        mundane[id] = {(x, y): c for y, line in enumerate(mun.split('\n')) for x, c in enumerate(line) if c != '#'}
    return recursive, mundane

# Order of directions throughout the script
UP, RIGHT, DOWN, LEFT = range(4)

def get_neighbors(pos):
    x, y = pos
    return [
        (x + dx, y + dy) for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0))
    ]

def bfs_mundane(grid, start, target):
    q = deque()
    visited = set()
    q.append((0, start))
    visited.add(start)
    while q:
        dist, node = q.popleft()
        if node == target:
            return dist
        for n in get_neighbors(node):
            if n in grid and n not in visited:
                q.append((dist + 1, n))
                visited.add(n)

# They are different enough that it's easier to make two functions
def bfs_recursive(grid, start, target, distances):
    q = deque()
    visited = set()
    q.append((0, *start))
    visited.add(start[0])
    target, target_exit = target
    while q:
        dist, node, entrance = q.popleft()
        room_type = grid[node]
        if node == target and (entrance, target_exit) in distances[room_type]:
            return dist + distances[room_type][entrance, target_exit]
        for _exit, neighbor in enumerate(get_neighbors(node)):
            if neighbor in grid and neighbor not in visited and (entrance, _exit) in distances[room_type]:
                new_dist = dist + distances[room_type][entrance, _exit] + 1
                # This is why we preserve the order UP, RIGHT, DOWN, LEFT, so they are diametrically opposed in Z_4
                new_entrance = (_exit + 2) % 4
                q.append((new_dist, neighbor, new_entrance))

def p1(recursive, mundane):
    distances = {}
    # assumption that all grids as square
    side = max(x for x, _ in mundane['T'])
    half = side // 2
    # Always keep order UP, RIGHT, DOWN, LEFT
    # Also assumption that we only enter and exit in the middle of each side
    exits = [
        (half, 0), (side, half), (half, side), (0, half)
    ]

    # Bottom layer
    for id in mundane:
        path_lengths = {}
        for (e1, p1), (e2, p2) in combinations(enumerate(exits), 2):
            if dist := bfs_mundane(mundane[id], p1, p2):
                path_lengths[e1, e2] = path_lengths[e2, e1] = dist
        distances[id] = path_lengths

    # Expand the recursions
    for _ in range(8):
        new_distances = {}
        for id in recursive:
            path_lengths = {}
            for (e1, p1), (e2, p2) in combinations(enumerate(exits), 2):
                if dist := bfs_recursive(recursive[id], (p1, e1), (p2, e2), distances):
                    path_lengths[e1, e2] = path_lengths[e2, e1] = dist
            new_distances[id] = path_lengths
        distances = new_distances

    print(bfs_recursive(recursive["T"], (exits[LEFT], LEFT), (exits[RIGHT], RIGHT), distances))

puzzle_input = parse_input()

p1(*puzzle_input)