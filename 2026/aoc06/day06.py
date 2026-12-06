from collections import defaultdict, deque
from functools import reduce
from math import sqrt
import networkx as nx
from itertools import pairwise

#%%
def parse_input(filename=0):
    g = defaultdict(set)
    with open(filename) as f:
        for line in f.readlines():
            node, others = line.strip().split('-')
            for o in others.split(','):
                g[node].add(o)
                g[o].add(node)

    return nx.Graph(g)
#%%

def get_distance(g, start, end):
    visited = set()
    q = deque()
    q.append((start, 0))
    while q:
        node, dist = q.popleft()
        visited.add(node)
        if node == end:
            return dist
        for neighbor in g[node]:
            if neighbor not in visited:
                q.append((neighbor, dist + 1))

def get_frontier(g, start, max_dist):
    visited = set()
    q = deque()
    q.append((start, 0))
    frontier = set()
    while q:
        node, dist = q.popleft()
        visited.add(node)
        if dist == max_dist:
            frontier.add(node)
        else:
            for neighbor in g[node]:
                if neighbor not in visited:
                    q.append((neighbor, dist + 1))
    return frontier

def p1(G):
    corners = [vertex for vertex in G if len(G[vertex]) == 2]
    dist = int(sqrt(len(G))) - 1
    print(
        reduce(
            lambda x, y: x & y,
            (nx.descendants_at_distance(G, corner, dist) for corner in corners[:-1])
        ).pop()
    )

def p2(G):
    # ID 1: 47, 30 (p2)
    # ID 2: 29, 59 (p1)
    # ID 3: 56, 35 (p3)
    # ID 2026: x, y
    '''diff1 positiv men diff2 negativ: d1
    diff2 positiv och diff3 negativ: d2
    '''
    d1 = 47 - 29
    d2 = 56 - 47
    sw = '1145'
    se = '98'
    p1 = '2'
    path = nx.shortest_path(G, sw, se)
    dist = [nx.shortest_path_length(G, v, p1) for v in path]
    diff = [x2 - x1 for x1, x2 in pairwise(dist)]
    i = diff.index(1)
    x0 = 29 - i
    y0 = 59 - dist[i]
    grid = {}
    SG = G
    y = y0
    while len(SG) > 0:
        path = nx.shortest_path(SG, sw, se)
        for x, node in enumerate(path, start=x0):
            grid[node] = (x, y)
        try:
            sw = [v for v in SG[sw] if v not in path].pop()
            se = [v for v in SG[se] if v not in path].pop()
        except:
            break
        y += 1
        SG = SG.subgraph(set(SG.nodes) - set(path))
    print(grid['2026'])


    # print([nx.shortest_path_length(G, x, '2026') for x in '123'])
    # print('Not done yet.')

puzzle_input = parse_input()

p1(puzzle_input.copy())
p2(puzzle_input.copy())
