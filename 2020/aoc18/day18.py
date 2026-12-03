#%%
import re
from collections import deque
from operator import add, mul

def parse_input(filename=0):
    with open(filename) as f:
        lines = [l.strip() for l in f.readlines()]
    return lines

def process_expr_1(expr):
    operands = deque(int(x) for x in re.findall(r'\d+', expr))
    operators = deque(x for x in re.findall(r'[\+\*]', expr))
    cur = operands.popleft()
    opmap = {'+': add, '*': mul}
    while operands:
        op = opmap[operators.popleft()]
        cur = op(cur, operands.popleft())
    return cur

def process_expr_2(expr):
    pattern = r'\d+ \+ \d+'
    while '+' in expr:
        for subexpr in re.findall(pattern, expr):
            expr = expr.replace(subexpr, str(eval(subexpr)))
    return eval(expr)
    

def process_line(line, process_expr=process_expr_1):
    pattern = r'\([^\(^\)]*\)'
    while '(' in line:
        for subexpr in re.findall(pattern, line):
            line = line.replace(subexpr, str(process_expr(subexpr)))
    return process_expr(line)

#%%
def p1(lines):
    print(sum(process_line(l) for l in lines))

def p2(lines):
    print(sum(process_line(l, process_expr_2) for l in lines))

puzzle_input = parse_input()

p1(puzzle_input[:])
p2(puzzle_input[:])
