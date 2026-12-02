from collections import Counter
from itertools import chain, pairwise

LOOKUP = {letter: pos for pos, letter in enumerate('roygbv')}

def b(filename: str):
    with open(filename) as file:
        while line := file.readline().rstrip('\n'):
            counter = Counter(chain('r', line))
            line_rearranged = "".join(letter * counter.get(letter, 0) for letter in 'rvbgyo')
            res = 0
            for prev, curr in pairwise(line_rearranged):
                prev_pos = LOOKUP[prev]
                curr_pos = LOOKUP[curr]
                if curr_pos <= prev_pos:
                    curr_pos += 6
                res += curr_pos - prev_pos
            print(res)

# b('./example.txt')
b('./input.txt')