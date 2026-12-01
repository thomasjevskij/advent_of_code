import re
from collections import defaultdict
from functools import reduce
from operator import mul

def parse_input(filename=0):
    with open(filename) as f:
        rules, your_ticket, nearby_tickets = f.read().split('\n\n')
    return (
        rules.split('\n'),
        [int(x) for x in your_ticket.split('\n')[1].split(',')],
        [[int(x) for x in t.split(',')] for t in nearby_tickets.split('\n')[1:]]
    )

def valid(rules, num):
    return any(valid_single(rules[k], num) for k in rules)

def valid_single(rule, num):
    return any(r[0] <= int(num) <= r[1] for r in rule)

def p1(rule_lines, your_ticket, nearby_tickets):
    rules = {}
    for line in rule_lines:
        key, args = line.split(': ')
        rules[key] = [
            tuple(
                int(x) for x in re.findall(r'\d+', s)
            ) for s in args.split(' or ')
        ]

    s = sum(num for t in nearby_tickets for num in t if not valid(rules, num))
    print(s)

    nearby_tickets = [
        t for t in nearby_tickets if all(valid(rules, num) for num in t)
    ]

    return rules, your_ticket, nearby_tickets

def p2(rules, your_ticket, nearby_tickets):
    fields = defaultdict(set)
    mapping = {}

    # let fields be a dict of field: set(indices)
    # where fields[f] := the set of valid indices f could have
    for k in rules:
        for i in range(len(your_ticket)):
            if all(valid_single(rules[k], t[i]) for t in nearby_tickets):
                fields[k].add(i)

    # at least one field f should have a set with only one index
    # Write that element into a separate answer dict and remove that index from all other sets
    # remove that field from fields
    while fields:
        min_key = min(fields, key=lambda x: len(fields[x]))
        idx = fields[min_key].pop()
        del fields[min_key]
        mapping[min_key] = idx
        for s in fields.values():
            if idx in s:
                s.remove(idx)

    print(
        reduce(
            mul,
            (your_ticket[mapping[k]] for k in mapping if k.startswith('departure'))
        )
    )

puzzle_input = parse_input()

p2(*p1(*puzzle_input[:]))
