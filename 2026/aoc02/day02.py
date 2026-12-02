from itertools import pairwise, combinations_with_replacement

def parse_input(filename=0):
    with open(filename) as f:
        line = f.read().strip()
    return line

def p1(program):
    order = 'roygbv'
    graph = {}
    # Make a graph of distances
    for node1, node2 in combinations_with_replacement(order, 2):
        if node1 != node2:
            graph[(node1, node2)] = (order.find(node2) - order.find(node1)) % len(order)
            graph[(node2, node1)] = (order.find(node1) - order.find(node2)) % len(order)
        else:
            graph[(node1, node2)] = 6

    # We always start at r
    print(sum(graph[x] for x in pairwise('r' + program)))

    return graph

def p2(program, graph):
    program = list(program)
    current = 'r'
    distance = 0
    while program:
        # Get all the edges from the graph going from current and pick the longest one
        next_step = max(
            (node2 for node1, node2 in graph if node1 == current and node2 in program),
            key=lambda x: graph[(current, x)]
        )
        program.remove(next_step)
        distance += graph[(current, next_step)]
        current = next_step
    print(distance)

puzzle_input = parse_input()

p2(puzzle_input, p1(puzzle_input))

