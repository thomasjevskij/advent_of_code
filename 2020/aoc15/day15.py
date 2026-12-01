def parse_input(filename=0):
    with open(filename) as f:
        nums = [int(x) for x in f.read().strip().split(',')]
    return nums

def memory(nums, n):
    seen = {}
    for i, num in enumerate(nums, start=1):
        seen[num] = i

    for i in range(i, n):
        if num in seen:
            last = seen[num]
            seen[num] = i
            num = i - last
        else:
            seen[num] = i
            num = 0
    return num

def p1(nums):
    print(memory(nums, 2020))

def p2(nums):
    print(memory(nums, 30000000))

puzzle_input = parse_input()

p1(puzzle_input[:])
p2(puzzle_input[:])
