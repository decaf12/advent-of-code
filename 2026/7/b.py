from collections import Counter, defaultdict, deque
from functools import reduce
from itertools import chain, combinations, pairwise, product
from math import ceil, inf
from pickletools import stackslice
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

        for (node1, node2), middle_node in middle_node_lookup.items():
            if curr_node != middle_node:
                continue
            if (node1 in coord_lookup) == (node2 in coord_lookup):
                continue
            if node1 in coord_lookup:
                end1, end2 = node1, node2
            else:
                end1, end2 = node2, node1
            x1, y1 = coord_lookup[end1]
            x_middle, y_middle = curr_x, curr_y
            dx, dy = x1 - x_middle, y1 - y_middle
            x2, y2 = x_middle - dx, y_middle - dy
            coord_lookup[end2] = x2, y2
            stack.append(end2)

    component = {'X'}
    stack = deque(['X'])
    while stack:
        curr_node = stack.pop()
        for next_node, _, _ in graph[curr_node]:
            if not next_node in component:
                component.add(next_node)
                stack.append(next_node)
        for (node1, node2), middle in middle_node_lookup.items():
            if node1 not in coord_lookup and node2 not in coord_lookup:
                print(node1)
            for next_node in (node1, node2, middle):
                if not next_node in component:
                    component.add(next_node)
                    stack.append(next_node)

    return [node for node in component if node not in coord_lookup]

# print(b('./example.txt'))
print(b('./input.txt'))