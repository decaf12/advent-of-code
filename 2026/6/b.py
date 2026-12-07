from collections import Counter, defaultdict, deque
from functools import reduce
from itertools import chain, combinations, pairwise, product
from math import ceil, inf, sqrt
from typing import List, Set, Tuple

POSLIST_EXAMPLE = [(11, 20), (10, 22), (12, 20)]
POSLIST_INPUT = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

NODE_EXAMPLE = 7
NODE_INPUT = 2026

def b(filename: str):
    graph = defaultdict(set)
    with open(filename) as file:
        while line := file.readline().rstrip('\n'):
            node, neighbours = line.split('-')
            node = int(node)
            for neighbour in neighbours.split(','):
                neighbour = int(neighbour)
                graph[node].add(neighbour)
                graph[neighbour].add(node)
       
    def get_perimeter(pos: Tuple[int], dist):
        x, y = pos
        res = set()
        for dx in range(dist + 1):
            dy = dist - dx
            res.add((x + dx, y + dy))
            res.add((x - dx, y + dy))
            res.add((x + dx, y - dy))
            res.add((x - dx, y - dy))
        return res
    
    def BFS(node: int):
        lookup = Counter()
        lookup[node] = 0
        queue = deque([(0, node)])
        while queue:
            curr_dist, curr_node = queue.popleft()
            next_dist = curr_dist + 1
            for next_node in graph[curr_node]:
                if next_node in lookup:
                    continue
                lookup[next_node] = next_dist
                queue.append((next_dist, next_node))
        return lookup
 
    visited = {1, 2, 3}
    stack = deque([1, 2, 3])
    while stack:
        curr_node = stack.pop()
        lookup = BFS(curr_node)
        dists = [lookup[node] for node in POSLIST_INPUT]
        poses = POSLIST_EXAMPLE if filename == './example.txt' else POSLIST_INPUT.values()
        overlap = reduce(lambda x, y: x & y, (get_perimeter(pos, dist) for pos, dist in zip(poses, dists)))
        res_set = set()
        for node in overlap:
            x, y = node
            if all(abs(x - pos_x) + abs(y - pos_y) == dist for (pos_x, pos_y), dist in zip(poses, dists)):
                res_set.add(node)
        if len(res_set) == 1:
            POSLIST_INPUT[curr_node] = res_set.pop()
        for next_node in graph[curr_node]:
            if next_node not in visited:
                visited.add(next_node)
                stack.append(next_node)
    print(POSLIST_INPUT.get(2026, inf))


print(b('./input.txt'))