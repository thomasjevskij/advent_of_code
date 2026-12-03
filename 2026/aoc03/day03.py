def parse_input(filename=0):
    with open(filename) as f:
        trees = frozenset(
            (x, y) for y, line in enumerate(f.readlines())
            for x, c in enumerate(line.strip())
            if c == '#'
        )
    return trees

def find_squares(trees, TL):
    candidates = (tree for tree in trees if TL[1] == tree[1] and TL[0] < tree[0])
    for TR in candidates:
        side = TR[0] - TL[0]
        BL, BR = ((x, y + side) for x, y in [TL, TR])
        if all(corner in trees for corner in (BL, BR)):
            yield (TL, TR, BL, BR)

def find_rotated_squares(trees, TL):
    candidates = (tree for tree in trees if TL[0] < tree[0] and TL[1] <= tree[1])
    for TR in candidates:
        dx, dy = (x2 - x1 for x1, x2 in zip(TL, TR))
        BL, BR = ((x - dy, y + dx) for x, y in [TL, TR])
        if all(corner in trees for corner in (BL, BR)):
            yield (TL, TR, BL, BR)

def p1(trees):
    print(len({s for t in trees for s in find_squares(trees, t)}))

def p2(trees):
    print(len({s for t in trees for s in find_rotated_squares(trees, t)}))

puzzle_input = parse_input()

p1(puzzle_input)
p2(puzzle_input)
