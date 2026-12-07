from collections import defaultdict
from functools import reduce
from itertools import pairwise, permutations
from math import sqrt
import networkx as nx

def parse_input(filename=0):
    g = defaultdict(set)
    with open(filename) as f:
        for line in f.readlines():
            node, others = line.strip().split('-')
            for o in others.split(','):
                g[node].add(o)
                g[o].add(node)

    return nx.Graph(g)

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
    '''ID 1: 47, 30 (p2)
    ID 2: 29, 59 (p1)
    ID 3: 56, 35 (p3)
    ID 2026: x, y

    diff1 positiv men diff2 negativ: d1
    diff2 positiv och diff3 negativ: d2
    d1 = 47 - 29 = 18
    d2 = 56 - 47 = 9
    '''
    side = int(sqrt(len(G)))
    p1, p2, p3 = '2', '1', '3'
    corners = [v for v in G if len(G[v]) == 2]
    # This loop is to figure out which pair of corners are southwest and southeast
    for c1, c2 in permutations(corners, 2):
        path = nx.shortest_path(G, c1, c2)
        if len(path) > side:
            continue
        # Get distances to each known vertex for the whole row
        dist1 = [nx.shortest_path_length(G, v, p1) for v in path]
        dist2 = [nx.shortest_path_length(G, v, p2) for v in path]
        dist3 = [nx.shortest_path_length(G, v, p3) for v in path]
        # When their derivative changes sign, we pass straight under them
        diff1, diff2, diff3 = (
            [x2 - x1 for x1, x2 in pairwise(d)] for d in (dist1, dist2, dist3)
        )
        # Since we know the distance in x between the three points, we can check
        # if we see the same distances in our diff vectors
        d1 = sum(x > 0 and y < 0 for x, y in zip(diff1, diff2))
        d2 = sum(x > 0 and y < 0 for x, y in zip(diff2, diff3))
        # We also need to check if p1 or p2 is closer to know if we are at the top
        # or at the bottom
        if (d1, d2) == (18, 9) and dist1[diff1.index(1)] > dist2[diff2.index(1)]:
            sw, se = c1, c2
            break

    # Straight under a point is where the diff vector changes sign
    i = diff1.index(1)
    x0 = 29 - i
    y0 = 59 - dist1[i]
    grid = {}
    SG = G
    y = y0
    # Now we can calculate the coordinates one row at a time
    while True:
        path = nx.shortest_path(SG, sw, se)
        for x, node in enumerate(path, start=x0):
            grid[node] = (x, y)
        # This is in a try/catch because it won't run on the last row
        try:
            sw = [v for v in SG[sw] if v not in path].pop()
            se = [v for v in SG[se] if v not in path].pop()
        except:
            break

        y += 1
        SG = SG.subgraph(set(SG.nodes) - set(path))

    print(*grid['2026'], sep=',')

puzzle_input = parse_input()

p1(puzzle_input.copy())
p2(puzzle_input.copy())
