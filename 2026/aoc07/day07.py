import re
import z3

def parse_input(filename=0):
    with open(filename) as f:
        lines = [line.strip() for line in f.readlines()]
    return lines

def get_location(instructions, key):
    s = instructions[key]
    if 'is at' in s:
        return tuple(map(int, re.findall(r'\d+', s)))
    if 'from' in s:
        dx, dy = map(int, re.findall(r'[\+\-]\d+', s))
        reference = s.split()[-1]
        x, y = get_location(instructions, reference)
        return (x + dx, y + dy)
    if 'between' in s:
        ref1, ref2 = re.findall(r'(\w+) and (\w+)', s)[0]
        x1, y1 = get_location(instructions, ref1)
        x2, y2 = get_location(instructions, ref2)
        dx = abs(x1 - x2) // 2
        dy = abs(y1 - y2) // 2
        return (min(x1, x2) + dx, min(y1, y2) + dy)

def p1(lines):
    instructions = {
        (x := line.split())[0]: line for line in lines
    }
    print(*get_location(instructions, 'SHOVEL'), sep=',')

def p2(lines):
    s = z3.Solver()
    v = {}
    def var(n):
        return (v.setdefault(n+ '_x', z3.Real(n + '_x')),
                v.setdefault(n+ '_y', z3.Real(n + '_y')))
    for line in lines:
        match line.split():
            case [n, 'is', 'at', p]:
                x, y = map(int, p.split(','))
                nx, ny = var(n)
                s.add(nx == x, ny == y)
            case [n, 'is', d, 'from', o]:
                x, y = map(int, d.split(','))
                nx, ny, ox, oy = *var(n), *var(o)
                s.add(nx == ox + x, ny == oy + y)
            case [n, 'is', 'between', a, 'and', b]:
                nx, ny, ax, ay, bx, by = *var(n), *var(a), *var(b)
                s.add(nx == (ax + bx) / 2, ny == (ay + by) / 2)
    s.check()
    m = s.model()
    
    print(*(m[v[f'X_{c}']] for c in 'xy'), sep=',')

puzzle_input = parse_input()

p1(puzzle_input[:])
p2(puzzle_input[:])
