from more_itertools import consume

def parse_input(filename=0):
    with open(filename) as f:
        lines = [l.strip() + ' else acc' if 'if' in l else l.strip() for l in f.readlines()]
    return lines

def p1(lines):
    acc = 2026
    for line in lines:
        acc = eval(line.split(' = ')[-1])
    print(acc)
    

def p2(lines):
    # Work backwards
    # If statements split into intervals
    # acc = 412
    # for line in lines:
    #     acc = eval(line.split(' = ')[-1])
    # print(acc)
    pass

puzzle_input = parse_input()

p1(puzzle_input[:])
p2(puzzle_input[:])
