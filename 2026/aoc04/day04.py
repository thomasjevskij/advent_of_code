def parse_input(filename=0):
    with open(filename) as f:
        lines = [l.strip() for l in f.readlines()]
    return lines

def shortest_repeat(code):
    for size in range(1, len(code) + 1):
        if all(
            len({*code[offset::size]} - {'?'}) <= 1
            for offset in range(len(code))
        ):
            return size

def p1(codes):
    print(sum(shortest_repeat(code) for code in codes))

def p2(codes):
    print(shortest_repeat(''.join(codes)))

puzzle_input = parse_input()

p1(puzzle_input[:])
p2(puzzle_input[:])
