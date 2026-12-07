from collections import Counter, defaultdict, deque
from functools import reduce
from itertools import chain, combinations, pairwise, product
from math import ceil, inf
from typing import Dict, List, Set, Tuple

def b(filename: str):
    graph = defaultdict(set)
    coord_lookup: Dict[str, Tuple[int, int]] = {}
    middle_node_lookup: Dict[Tuple[int, int], int] = {}
    with open(filename) as file:
        while line := file.readline().rstrip('\n'):
            if 'is at' in line:
                node, coords = line.split(' is at ')
                x, y = map(int, coords.split(','))
                coord_lookup[node] = (x, y)
            elif 'from' in line:
                node1, rest = line.split(' is ')
                delta, node2 = rest.split(' from ')
                dx, dy = map(int, delta.split(','))
                graph[node1].add((node2, -dx, -dy))
                graph[node2].add((node1, dx, dy))
            elif 'between' in line:
                middle_node, rest = line.split(' is between ')
                node1, node2 = sorted(rest.split(' and '))
                middle_node_lookup[(node1, node2)] = middle_node
    
    stack = deque(coord_lookup)
    while stack:
        curr_node = stack.pop()
        if (type(curr_node) != str):
            print('test')
        curr_x, curr_y = coord_lookup[curr_node]
        for next_node, dx, dy in graph[curr_node]:
            if next_node in coord_lookup:
                continue
            next_x, next_y = curr_x + dx, curr_y + dy
            coord_lookup[next_node] = next_x, next_y
            stack.append(next_node)

        for other_node, (other_x, other_y) in list(coord_lookup.items()):
            if curr_node == other_node:
                continue
            pair = (curr_node, other_node) if curr_node < other_node else (other_node, curr_node)
            middle_node = middle_node_lookup.get(pair)
            if not middle_node:
                continue
            if middle_node in coord_lookup:
                continue
            middle_x, middle_y = (curr_x + other_x) // 2, (curr_y + other_y) // 2
            coord_lookup[middle_node] = middle_x, middle_y
            stack.append(middle_node)

    line_lookup = defaultdict(set)
    for (x1, y1), (x2, y2) in combinations(coord_lookup.values(), 2):
        dx, dy = x2 - x1, y2 - y1
        slope = dy / dx if dx else inf
        intercept = y1 - slope * x1 if dx else x1
        line = line_lookup[(slope, intercept)]
        line.add((x1, y1))
        line.add((x2, y2))
    for key, vals in list(line_lookup.items()):
        if len(vals) < 3:
            line_lookup.pop(key)
    for (slope1, intercept1), (slope2, intercept2) in combinations(line_lookup, 2):
        middle1 = sorted(line_lookup[(slope1, intercept1)])[1]
        middle2 = sorted(line_lookup[(slope2, intercept2)])[1]
        if middle1 == middle2:
            print(middle1)

# print(b('./example.txt'))
print(b('./input.txt'))