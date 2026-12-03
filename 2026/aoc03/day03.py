def parse_input(filename=0):
    with open(filename) as f:
        trees = frozenset(
            (x, y) for y, line in enumerate(f.readlines())
            for x, c in enumerate(line.strip())
            if c == '#'
        )
    return trees

def find_squares(trees, TL):
    for TR in trees:
        if TL[1] == TR[1] and TR[0] > TL[0]:
            side = TR[0] - TL[0]
            BL = (TL[0], TL[1] + side)
            BR = (TR[0], TR[1] + side)
            if BL in trees and BR in trees:
                yield (TL, TR, BL, BR)

def find_rotated_squares(trees, TL):
    for TR in trees:
        if TL == TR:
            continue
        side_x, side_y = TR[0] - TL[0], TR[1] - TL[1]
        BL = (TL[0] - side_y, TL[1] + side_x)
        BR = (TR[0] - side_y, TR[1] + side_x)
        if BL in trees and BR in trees:
            yield tuple(sorted((TL, TR, BL, BR)))

def p1(trees):
    print(len({s for t in trees for s in find_squares(trees, t)}))

def p2(trees):
    print(len({s for t in trees for s in find_rotated_squares(trees, t)}))

puzzle_input = parse_input()

p1(puzzle_input)
p2(puzzle_input)
