from collections import Counter
from itertools import chain, pairwise

LOOKUP = {letter: pos for pos, letter in enumerate('roygbv')}

def a(filename: str):
    with open(filename) as file:
        while line := file.readline().rstrip('\n'):
            res = 0
            for prev, curr in pairwise(chain('r', line)):
                prev_pos = LOOKUP[prev]
                curr_pos = LOOKUP[curr]
                if curr_pos <= prev_pos:
                    curr_pos += 6
                res += curr_pos - prev_pos
            print(res)

# a('./example.txt')
a('./input.txt')