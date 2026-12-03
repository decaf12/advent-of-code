from collections import Counter, defaultdict
from itertools import combinations, product
from typing import List, Set

def b(filename: str):
    positions: Set[int] = set()
    with open(filename) as file:
        y = 0
        while line := file.readline().rstrip('\n'):
            positions.update({(x, y) for x, char in enumerate(line) if char == '#'})
            y += 1

    res = 0
    for (x1, y1), (x2, y2) in product(positions, repeat=2):
        if x2 <= x1:
            continue
        if y2 < y1:
            continue
        dx, dy = x2 - x1, y2 - y1
        x3, y3 = x2 - dy, y2 + dx
        x4, y4 = x1 - dy, y1 + dx
        if (x3, y3) in positions and (x4, y4) in positions:
            res += 1
    return res

print(b('./example.txt'))
print(b('./input.txt'))