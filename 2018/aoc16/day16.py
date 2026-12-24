from more_itertools import consume

def parse_input(filename=0):
    with open(filename) as f:
        examples, program = f.read().split('\n\n\n\n')
    return [parse_example(example) for example in examples.split('\n\n')], list(
        map(lambda line: [int(x) for x in line.split()], program.strip().split('\n'))
    )

def parse_example(example):
    before, inst, after = example.split('\n')
    return (
        eval(before.split(': ')[-1]),
        [int(x) for x in inst.split()],
        eval(after.split(': ')[-1])
    )

def addr(regs, A, B, C):
    regs[C] = regs[A] + regs[B]
    return regs

def addi(regs, A, B, C):
    regs[C] = regs[A] + B
    return regs

def mulr(regs, A, B, C):
    regs[C] = regs[A] * regs[B]
    return regs

def muli(regs, A, B, C):
    regs[C] = regs[A] * B
    return regs

def banr(regs, A, B, C):
    regs[C] = regs[A] & regs[B]
    return regs

def bani(regs, A, B, C):
    regs[C] = regs[A] & B
    return regs

def borr(regs, A, B, C):
    regs[C] = regs[A] | regs[B]
    return regs

def bori(regs, A, B, C):
    regs[C] = regs[A] | B
    return regs

def setr(regs, A, _, C):
    regs[C] = regs[A]
    return regs

def seti(regs, A, _, C):
    regs[C] = A
    return regs

def gtir(regs, A, B, C):
    regs[C] = 1 if A > regs[B] else 0
    return regs

def gtri(regs, A, B, C):
    regs[C] = 1 if regs[A] > B else 0
    return regs

def gtrr(regs, A, B, C):
    regs[C] = 1 if regs[A] > regs[B] else 0
    return regs

def eqir(regs, A, B, C):
    regs[C] = 1 if A == regs[B] else 0
    return regs

def eqri(regs, A, B, C):
    regs[C] = 1 if regs[A] == B else 0
    return regs

def eqrr(regs, A, B, C):
    regs[C] = 1 if regs[A] == regs[B] else 0
    return regs

funcs = [addr, addi, mulr, muli, banr, bani, borr, bori, setr, seti,
         gtir, gtri, gtrr, eqir, eqri, eqrr]

def try_funcs(regs, inst, answer):
    return {f for f in funcs if f(regs.copy(), *inst) == answer}

def p1and2(examples, program):
    clues = [
        (opcode, try_funcs(regs, inst, answer))
        for regs, (opcode, *inst), answer in examples
    ]
    print(sum(len(candidates) >= 3 for _, candidates in clues))

    opcodes = {}
    while clues:
        opcode, fset = min(clues, key=lambda x: len(x[-1]))
        f = opcodes[opcode] = fset.pop()
        clues = [
            (opcode, fset - {f}) for opcode, fset in clues
            if opcode not in opcodes
        ]

    regs = [0, 0, 0, 0]
    consume(opcodes[opcode](regs, *inst) for opcode, *inst in program)
    print(regs[0])

puzzle_input = parse_input()

p1and2(*puzzle_input[:])
