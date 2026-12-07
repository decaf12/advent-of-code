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

        for (node1, node2), middle_node in middle_node_lookup.items():
            if curr_node == middle_node:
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
            elif curr_node == node1 or curr_node == node2:
                other_node = node2 if curr_node == node1 else node1
                if middle_node in coord_lookup or other_node not in coord_lookup:
                    continue
                other_x, other_y = coord_lookup[other_node]
                middle_x, middle_y = (curr_x + other_x) // 2, (curr_y + other_y) // 2
                coord_lookup[middle_node] = middle_x, middle_y
                stack.append(middle_node)

    stack.clear()
    for (node1, node2), middle in middle_node_lookup.items():
        no_coords = [node for node in (node1, node2, middle) if node not in coord_lookup]
        if len(no_coords) != 1:
            continue
        no_coord_node = no_coords[0]
        stack.append(no_coord_node)
        if no_coord_node == middle:
            x1, y1 = coord_lookup[node1]
            x2, y2 = coord_lookup[node2]
            coord_lookup[no_coord_node] = (x1 + x2) // 2, (y1 + y2) // 2
        else:
            other_node = node2 if no_coord_node == node1 else node1
            x_middle, y_middle = coord_lookup[middle]
            x_other, y_other = coord_lookup[other_node]
            dx, dy = x_other - x_middle, y_other - y_middle
            coord_lookup[no_coord_node] = x_middle - dx, y_middle - dy
        stack.append(no_coord_node)

    while stack:
        curr_node = stack.pop()
        curr_x, curr_y = coord_lookup[curr_node]
        for next_node, dx, dy in graph[curr_node]:
            if next_node in coord_lookup:
                continue
            next_x, next_y = curr_x + dx, curr_y + dy
            coord_lookup[next_node] = next_x, next_y
            stack.append(next_node)

        for (node1, node2), middle_node in middle_node_lookup.items():
            if curr_node == middle_node:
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
            elif curr_node == node1 or curr_node == node2:
                other_node = node2 if curr_node == node1 else node1
                if middle_node in coord_lookup or other_node not in coord_lookup:
                    continue
                other_x, other_y = coord_lookup[other_node]
                middle_x, middle_y = (curr_x + other_x) // 2, (curr_y + other_y) // 2
                coord_lookup[middle_node] = middle_x, middle_y
                stack.append(middle_node)


    component = {'X'}
    stack = deque(['X'])
    while stack:
        curr_node = stack.pop()
        for next_node, _, _ in graph[curr_node]:
            if not next_node in component:
                component.add(next_node)
                stack.append(next_node)
        for (node1, node2), middle in middle_node_lookup.items():
            if curr_node not in (node1, node2, middle):
                continue
            for node in node1, node2, middle:
                if node == curr_node:
                    continue
                if node in component:
                    continue
                component.add(node)
                stack.append(node)

    unknown_lines = set()
    for node in component:
        for (node1, node2), middle_node in middle_node_lookup.items():
            if node in (node1, node2, middle_node):
                missing_count = sum(node not in coord_lookup for node in (node1, node2, middle_node))
                unknown_lines.add((node1, node2, middle_node))
    # for node in component:
    #     print(f"{node}:{graph[node]}")

    for node, neighbours in graph.items():
        if node not in coord_lookup and any(neighbour in coord_lookup for neighbour, _, _ in neighbours):
            print(node)

    print(unknown_lines)

    for (node1, node2), middle in middle_node_lookup.items():
        no_coords = [node for node in (node1, node2, middle) if node not in coord_lookup]
        if no_coords:
            print(no_coords)
    # return coord_lookup['X']

# print(b('./example.txt'))
print(b('./input.txt'))