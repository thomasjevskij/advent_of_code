import re

def parse_input(filename=0):
    with open(filename) as f:
        lines = [l.strip() for l in f.readlines()]
    return lines

def write(mem, address, mask, value):
    if 'X' not in mask:
        mem[address | int(mask, 2)] = value
    else:
        write(mem, address, mask.replace('X', '0', 1), value)
        write(mem, address, mask.replace('X', '1', 1), value)

def p1(lines):
    mem = {}
    for line in lines:
        arg, val = line.split(' = ')
        if arg == 'mask':
            mask = val
        else:
            val = int(val)
            result = val & int(mask.replace('X', '1'), 2) | int(mask.replace('X', '0'), 2)
            address = int(re.search(r'\d+', arg)[0])
            mem[address] = result
    print(sum(mem.values()))

def p2(lines):
    mem = {}
    for line in lines:
        arg, val = line.split(' = ')
        if arg == 'mask':
            mask = val
        else:
            val = int(val)
            address = int(re.search(r'\d+', arg)[0])
            address &= int(mask.replace('0', '1').replace('X', '0'), 2)
            write(mem, address, mask, val)
    print(sum(mem.values()))

puzzle_input = parse_input()

p1(puzzle_input[:])
p2(puzzle_input[:])
