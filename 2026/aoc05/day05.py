from itertools import product
from collections import deque

def parse_input(filename=0):
    with open(filename) as f:
        buttons = [x.strip('[]') for x in f.read().strip().split()]
    return buttons

def press_button(button, num):
    if button.startswith('*'):
        return num * int(button[1:])
    if button.startswith('/'):
        return num // int(button[1:])
    if '->' in button:
        A, B = button.split('->')
        return int(str(num).replace(A, B))
    if button == 'oct':
        return int(oct(num)[2:])
    if button == 'bksp':
        return int(str(num)[:-1] or '0')
    return int(str(num) + button)

def p1(buttons):
    nums = set()
    nums.add(0)
    for seq in product(buttons, repeat=3):
        num = 0
        for button in seq:
            num = press_button(button, num)
        nums.add(num)

    print(sum(nums))

def p2(buttons):
    visited = set()
    q = deque([0])
    while q:
        num = q.popleft()
        visited.add(num)
        q.extend(
            filter(
                lambda n: n < 10000 and n not in visited,
                (press_button(button, num) for button in buttons)
            )
        )

    print(sum(visited))

puzzle_input = parse_input()

p1(puzzle_input[:])
p2(puzzle_input[:])
