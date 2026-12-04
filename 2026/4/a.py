from collections import Counter, defaultdict
from itertools import chain, combinations, pairwise
from math import ceil, inf
from typing import List, Set

def match(cycle: str, target: str):
    cycle_len = len(cycle)
    cycle_count = ceil(len(target) / cycle_len)
    match_letter = [''] * cycle_len
    for pos, (a, b) in enumerate(zip(cycle * cycle_count, target)):
        pos_in_cycle = pos % cycle_len
        curr_match = match_letter[pos_in_cycle]
        if a == '?' and b == '?':
            continue
        if a == '?' and b != '?':
            if curr_match:
                if curr_match != b:
                    return False
            else:
                match_letter[pos_in_cycle] = b
        elif a != '?' and b == '?':
            continue
        else:
            if a != b:
                return False
    return True

def a(filename: str):
    res = 0
    with open(filename) as file:
        while line := file.readline().rstrip('\n'):
            n = len(line)
            instructions = inf
            for cycle_len in range(1, n + 1):
                cycle = line[:cycle_len]
                if match(cycle, line):
                    instructions = min(instructions, cycle_len)
            res += instructions
    return res

# print(a('./example.txt'))
print(a('./input.txt'))