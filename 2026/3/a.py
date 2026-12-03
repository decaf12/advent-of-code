from bisect import bisect_left
from collections import Counter, defaultdict
from itertools import chain, combinations, pairwise
from typing import List, Set

def a(filename: str):
    poslist_lookup: List[Set[int]] = []
    with open(filename) as file:
        while line := file.readline().rstrip('\n'):
            poslist_lookup.append({pos for pos, char in enumerate(line) if char == '#'})
    line_count = len(poslist_lookup)

    res = 0
    for y1, y2 in combinations(range(line_count), 2):
        overlap = sorted(poslist_lookup[y1] & poslist_lookup[y2])
        if len(overlap) < 2:
            continue
        n = len(overlap)
        side_len = abs(y2 - y1)
        for pos1, x1 in enumerate(overlap):
            x2 = x1 + side_len
            pos2 = bisect_left(overlap, x2, pos1)
            if pos2 == n:
                break
            if overlap[pos2] == x2:
                res += 1
    return res

print(a('./example.txt'))
print(a('./input.txt'))