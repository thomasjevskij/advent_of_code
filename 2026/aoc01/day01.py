from functools import reduce
from operator import mul

def parse_input(filename=0):
    with open(filename) as f:
        lines = [l.strip() for l in f.readlines()]
    return lines

def p1(lines):
    l = sorted(frozenset(lines), key=lambda x: lines.count(x))
    print(*(reduce(mul, map(int, x)) for x in (l[-3:], l[:3])), sep='\n')

puzzle_input = parse_input()

p1(puzzle_input[:])
