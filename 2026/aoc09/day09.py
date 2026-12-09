#%%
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

def special_replace(grid):
    '''Look for all points with two . neighbors and one valid circuit neighbor.
    For each such point, find the valid circuit and make a walk. If the walk exit
    is a neighbor, that point can be excluded for connecting.
    '''
    points = [
        p for p in grid if grid[p] == '.']
    for p in points:
        # if sum(grid[n] == '.' for n in get_neighbors(p)) < 2:
        #     continue
        neighbors = get_neighbors(p)
        if sum(grid[n] == '.' for n in neighbors) < 2:
            continue
        up, right, down, left = neighbors
        candidates = {n for n in neighbors if grid[n] == '.'}
        # print(p, candidates)
        # Check one neighbor at a time for a valid circuit
        if grid[up] in '|7F':
            exit = walk(grid, up, (0, -1))
            candidates -= {up, exit}
            if len(candidates) == 1:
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
                valid = candidates.pop()
                if valid == left:
                    grid[p] = '7'
                elif valid == up:
                    grid[p] == '|'
                elif valid == right:
                    grid[p] = 'F'
        elif grid[left] in '-FL':
            exit = walk(grid, left, (-1, 0))
            candidates -= {left, exit}
            if len(candidates) == 1:
                valid = candidates.pop()
                if valid == up:
                    grid[p] = 'J'
                elif valid == right:
                    grid[p] = '-'
                elif valid == down:
                    grid[p] == '7'
            


def get_neighbors(p):
    # Returns up, right, down, left
    x, y = p
    return [(x, y - 1), (x + 1, y), (x, y + 1), (x - 1, y)]

def walk(grid, start, d):
    cur = start
    while grid[cur] != '.':
        x, y = cur
        dx, dy = d
        if grid[cur] in '7L':
            d = (dy, dx)
        if grid[cur] in 'FJ':
            d = (-dy, -dx)
        cur = (x + d[0], y + d[1])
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

    return grid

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
    # print_grid(grid)
    # print_grid(grid)
    while True:
        special_replace(grid)
        points = (k for k in grid if grid[k] == '.')
        if sum(replace(grid, p) for p in points) == 0:
            break
    # print_grid(grid)
    print(sum((1 + 1000 * x + y) * scores[grid[(x, y)]] for x, y in grid))
    points = (k for k in grid if grid[k] == '.')
    special_points = [p for p in points if sum(grid[n] =='.' for n in get_neighbors(p))]
    print(len(special_points))
#%%
puzzle_input = parse_input()

p1(puzzle_input)
p2(puzzle_input)

# Blueprint from google for longest cycle
# from collections import defaultdict


# def solve_hamiltonian_cycle(adj):
#   """
#     adj: dict mapping node -> list/set of neighbor nodes (undirected).
#     Returns: list of 19,030 nodes in cycle order (last node connects back to first),
#              or None if no single cycle visiting all nodes exists.
#     """
#   total_nodes = len(adj)
#   junctions = [u for u, nbrs in adj.items() if len(nbrs) != 2]
#   junction_set = set(junctions)

#   if not junctions:
#     # Graph already consists solely of degree-2 nodes; verify it's 1 connected cycle
#     start = next(iter(adj))
#     cycle = []
#     prev, curr = None, start
#     while True:
#       cycle.append(curr)
#       n1, n2 = adj[curr]
#       nxt = n1 if n2 == prev else n2
#       if nxt == start:
#         break
#       prev, curr = curr, nxt
#     return cycle if len(cycle) == total_nodes else None

#   # 1. Contract degree-2 chains into indexed edges between junctions
#   edges = []  # (u, v, internal_nodes, is_mandatory)
#   visited_half_edges = set()
#   visited_deg2 = 0

#   for u in junctions:
#     for nbr in adj[u]:
#       if (u, nbr) in visited_half_edges:
#         continue

#       path = []
#       prev, curr = u, nbr
#       visited_half_edges.add((prev, curr))

#       while curr not in junction_set:
#         path.append(curr)
#         visited_deg2 += 1
#         n1, n2 = adj[curr]
#         nxt = n1 if n2 == prev else n2
#         prev, curr = curr, nxt
#         visited_half_edges.add((prev, curr))

#       visited_half_edges.add((curr, prev))
#       v = curr
#       # Any chain containing >= 1 degree-2 node MUST be used in a full cycle
#       is_mandatory = len(path) > 0
#       edges.append((u, v, path, is_mandatory))

#   # If there is a disconnected loop of pure degree-2 nodes, no single cycle exists
#   if len(junctions) + visited_deg2 != total_nodes:
#     return None

#   num_j = len(junctions)
#   j_idx = {u: i for i, u in enumerate(junctions)}
#   inc_edges = [[] for _ in range(num_j)]
#   for eid, (u, v, _, _) in enumerate(edges):
#     inc_edges[j_idx[u]].append(eid)
#     if u != v:
#       inc_edges[j_idx[v]].append(eid)

#   # State: 0 = undecided, 1 = forced IN, -1 = eliminated OUT
#   init_state = [1 if e[3] else 0 for e in edges]

#   def propagate(state):
#     state = list(state)
#     changed = True
#     while changed:
#       changed = False
#       parent = list(range(num_j))

#       def find(x):
#         while parent[x] != x:
#           parent[x] = parent[parent[x]]
#           x = parent[x]
#         return x

#       forced_count = 0
#       for eid, st in enumerate(state):
#         if st == 1:
#           forced_count += 1
#           u, v = j_idx[edges[eid][0]], j_idx[edges[eid][1]]
#           if u == v:
#             # Self-loop is only valid if there is just 1 junction in the whole graph
#             if num_j > 1:
#               return None
#             continue
#           ru, rv = find(u), find(v)
#           if ru == rv:
#             # Closing a cycle is only valid on the very last edge (forced_count == num_j)
#             if forced_count < num_j:
#               return None
#           else:
#             parent[ru] = rv

#       # Enforce exact degree == 2 at every junction
#       for i in range(num_j):
#         forced = [eid for eid in inc_edges[i] if state[eid] == 1]
#         undecided = [eid for eid in inc_edges[i] if state[eid] == 0]

#         if len(forced) > 2 or len(forced) + len(undecided) < 2:
#           return None

#         # 2 edges already chosen -> eliminate all others
#         if len(forced) == 2 and undecided:
#           for eid in undecided:
#             state[eid] = -1
#             changed = True

#         # Only 2 possible edges left -> both are forced
#         elif len(forced) + len(undecided) == 2 and undecided:
#           for eid in undecided:
#             state[eid] = 1
#             changed = True

#       # Ban any undecided edge that would prematurely close a sub-cycle
#       if forced_count < num_j - 1:
#         for eid, st in enumerate(state):
#           if st == 0:
#             u, v = j_idx[edges[eid][0]], j_idx[edges[eid][1]]
#             if u == v or find(u) == find(v):
#               state[eid] = -1
#               changed = True

#     return state

#   def backtrack(state):
#     state = propagate(state)
#     if state is None:
#       return None

#     if 0 not in state:
#       return state if sum(1 for s in state if s == 1) == num_j else None

#     # Pick an undecided edge on the most constrained junction
#     best_eid = None
#     best_score = 999
#     for i in range(num_j):
#       undecided = [eid for eid in inc_edges[i] if state[eid] == 0]
#       if 0 < len(undecided) < best_score:
#         best_score = len(undecided)
#         best_eid = undecided[0]

#     for choice in (1, -1):
#       next_state = list(state)
#       next_state[best_eid] = choice
#       res = backtrack(next_state)
#       if res is not None:
#         return res
#     return None

#   final_state = backtrack(init_state)
#   if final_state is None:
#     return None

#   # 2. Reconstruct the full 19,030-node cycle
#   chosen_adj = defaultdict(list)
#   for eid, st in enumerate(final_state):
#     if st == 1:
#       u, v, path, _ = edges[eid]
#       chosen_adj[u].append((v, path))
#       chosen_adj[v].append((u, list(reversed(path))))

#   start = junctions[0]
#   full_cycle = [start]
#   prev, curr = None, start

#   while True:
#     # Pick either neighbor on the first step; afterward, don't go backward
#     candidates = [
#         (nxt, p)
#         for nxt, p in chosen_adj[curr]
#         if nxt != prev or len(chosen_adj[curr]) == 1
#     ]
#     # Handle parallel edges between two junctions cleanly
#     if prev is not None and len(candidates) > 1:
#       candidates = [c for c in candidates if c[0] != prev]
#     nxt, p = candidates[0]
#     if nxt == start and len(full_cycle) + len(p) == total_nodes:
#       full_cycle.extend(p)
#       break
#     full_cycle.extend(p)
#     full_cycle.append(nxt)
#     prev, curr = curr, nxt

#   return full_cycle
