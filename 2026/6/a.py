from collections import Counter, defaultdict, deque
from functools import reduce
from itertools import chain, combinations, pairwise, product
from math import ceil, inf
from typing import List, Set

def a(filename: str):
    graph = defaultdict(set)
    with open(filename) as file:
        while line := file.readline().rstrip('\n'):
            node, neighbours = line.split('-')
            node = int(node)
            for neighbour in neighbours.split(','):
                neighbour = int(neighbour)
                graph[node].add(neighbour)
                graph[neighbour].add(node)
    
    min_indegree = min(len(neighbours) for neighbours in graph.values())
    queue = deque(node for node, neighbours in graph.items() if len(neighbours) == min_indegree)
    while queue:
        curr_node = queue.popleft()
        for next_node in graph[curr_node]:
            next_neighbours = graph[next_node]
            next_neighbours.remove(curr_node)
            if len(next_neighbours) == min_indegree:
                queue.append(next_node)
    return curr_node

# print(a('./example.txt'))
print(a('./input.txt'))