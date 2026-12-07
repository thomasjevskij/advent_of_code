import re

def parse_input(filename=0):
    with open(filename) as f:
        rules, messages = [
            [line.strip() for line in lines.split('\n')] for lines in f.read().split('\n\n')
        ]
    return rules, messages

def chars_to_match(rules, line, rule):
    if '|' in rule:
        return min(
            chars_to_match(rules, line, r) for r in rule.split(' | ')
        )
    if ' ' in rule:
        r1, r2 = rule.split()
        # Match first part of the subrule
        chars = chars_to_match(rules, line, r1)
        # If we failed to match first part of the subrule
        if chars >= len(line):
            return 1e10
        # Keep processing the rest of the line
        # line = line[chars:]
        chars += chars_to_match(rules, line[chars:], r2)
        return min(chars, 1e10)
    # If it's not got a | or a space, it's a either a number or a character
    if rule.isnumeric():
        # Then we dig deeper in the tree
        return chars_to_match(rules, line, rules[rule])
    chars = line.find(rule)
    # Either we ate up a character, or it wasn't in the string and then we failed in this branch
    return chars + 1 if chars >= 0 else 1e10

def p1(rules, messages):
    d = {}
    for rule in rules:
        key, val = rule.split(': ')
        d[key] = val.strip('"')
    print(
        sum(chars_to_match(d, message, d['0']) == len(message) for message in messages)
    )

def p2(lines):
    print('Not done yet.')

puzzle_input = parse_input()

p1(*puzzle_input[:])
p2(puzzle_input[:])
