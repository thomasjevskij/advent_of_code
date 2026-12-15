from more_itertools import consume

def parse_input(filename=0):
    with open(filename) as f:
        lines = [l.strip() for l in f.readlines()]
    return lines

def process(line, start, end):
    intvs = []
    match line.split()[2:]:
        case [num, '-', 'acc']:
            num = int(num)
            intvs.append([num - end, num - start])
        case ['acc', '+', num]:
            num = int(num)
            intvs.append((start - num, end - num))
        case [num, '-', 'acc', 'if', 'acc', '<', carg]:
            carg, num = map(int, (carg, num))
            if start >= carg:
                intvs.append([start, end])
            elif end >= carg:
                intvs.append([carg, end])
            if num - start < carg:
                intvs.append([num - end, num - start])
            elif num - end < carg:
                intvs.append([num - end, carg - 1])
        case ['acc', '+', num, 'if', 'acc', '<', carg]:
            carg, num = map(int, (carg, num))
            if start >= carg:
                intvs.append([start, end])
            elif end >= carg:
                intvs.append([carg, end])
            if end - num < carg:
                intvs.append([start - num, end - num])
            elif start - num < carg:
                intvs.append([start - num, carg - 1])
        case [num, '-', 'acc', 'if', 'acc', '>', carg]:
            carg, num = map(int, (carg, num))
            if end <= carg:
                intvs.append([start, end])
            elif start <= carg:
                intvs.append([start, carg])
            if num - end > carg:
                intvs.append([num - end, num - start])
            elif num - start > carg:
                intvs.append([carg + 1, num - start])
        case ['acc', '+', num, 'if', 'acc', '>', carg]:
            carg, num = map(int, (carg, num))
            if end <= carg:
                intvs.append([start, end])
            elif start <= carg:
                intvs.append([start, carg])
            if start - num > carg:
                intvs.append([start - num, end - num])
            elif end - num > carg:
                intvs.append([carg + 1, end - num])
    return intvs

def merge(intvs):
    intvs.sort()
    i = 1
    while i < len(intvs):
        if intvs[i - 1][1] + 1 >= intvs[i][0]:
            intvs[i - 1][1] = max(intvs[i - 1][1], intvs.pop(i)[1])
        else:
            i += 1
    return intvs

def p1(lines):
    acc = 2026
    for line in lines:
        l = line.split(' = ')[-1]
        acc = eval(l + ' else acc' if 'if' in l else l)
    print(acc)
    
def p2(lines):
    intvs = [[2026, 2026]]
    for line in reversed(lines):
        new_intvs = []
        for start, end in intvs:
            new_intvs.extend(process(line, start, end))
        intvs = merge(new_intvs)
    print(sum(end - start + 1 for start, end in intvs))

puzzle_input = parse_input()

p1(puzzle_input[:])
p2(puzzle_input[:])
