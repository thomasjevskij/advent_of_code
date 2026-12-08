from math import isqrt

def parse_input(filename=0):
    with open(filename) as f:
        lines = [l.strip() for l in f.readlines()]
    seed = lines[0].split(': ')[-1]
    start = int(lines[1].split(': ')[-1])
    length = int(lines[2].split(': ')[-1])
    return seed, start, length

def locate(seed, p):
    m = len(seed)
    while p > m:
        d = p - m
        n = (isqrt(8 * d + 1) - 1) // 2
        if n * (n + 1) // 2 < d:
            n += 1
        L = m + n * (n + 1) // 2
        p = L + n - p
    return seed[p - 1]

def p1(seed, start, length):
    n = 1
    while len(seed) < start + length:
        i1 = n - 1
        seed += seed[i1:i1 + n][::-1]
        n += 1
    print(seed[start - 1:start - 1 + length])

def p2(seed, start, length):
    start += 100000000000000
    print(''.join(locate(seed, p) for p in range(start, length + start)))

puzzle_input = parse_input()

p1(*puzzle_input)
p2(*puzzle_input)
