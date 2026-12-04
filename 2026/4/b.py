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

def b(filename: str):
    barcode_arr = []
    with open(filename) as file:
        while line := file.readline().rstrip('\n'):
            barcode_arr.append(line)
    barcode = "".join(barcode_arr)
    n = len(barcode)
    res = inf
    for cycle_len in range(1, n + 1):
        cycle = barcode[:cycle_len]
        if match(cycle, barcode):
            res = min(res, cycle_len)
    return res

# print(b('./example.txt'))
print(b('./input.txt'))