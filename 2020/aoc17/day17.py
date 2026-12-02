from itertools import product

def parse_input(filename=0):
    with open(filename) as f:
        cells = frozenset(
            (x, y, 0) for y, line in enumerate(f.readlines())
            for x, c in enumerate(line.strip())
            if c == '#'
        )

    return cells

def neighbors(u):
    yield from (
        tuple(x + a for x, a in zip(u, v))
        for v in product((-1, 0, 1), repeat=len(u))
        if any(x != 0 for x in v)
    )

def simulate_cycle(active):
    inactive = frozenset(
        n for a in active for n in neighbors(a) if n not in active
    )
    
    return frozenset(a for a in active if 2 <= sum(n in active for n in neighbors(a)) <= 3) \
    | frozenset(a for a in inactive if sum(n in active for n in neighbors(a)) == 3)

def solve(active):
    for _ in range(6):
        active = simulate_cycle(active)
    print(len(active))

puzzle_input = parse_input()

solve(puzzle_input)
solve(frozenset((*a, 0) for a in puzzle_input))
