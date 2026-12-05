from collections import Counter, defaultdict
from functools import reduce
from itertools import chain, combinations, count, pairwise, product
from math import ceil, inf
from typing import List, Set

def to_num(arr: List[int]):
    return reduce(lambda x, y: x * 10 + y, arr, 0)

def to_arr(num: int):
    if not num:
        return [0]
    res = []
    while num:
        num, digit = divmod(num, 10)
        res.append(digit)
    res.reverse()
    return res

def b(filename: str):
    with open(filename) as file:
        line = file.readline().rstrip('\n').split()
    tokens = [token[1:-1] for token in line]
    
    res = {0}
    for _ in count():
        next_res = res.copy()
        for token in tokens:
            next_res.update(process(prev, token) for prev in res)
        if len(next_res) == len(res):
            break
        res = next_res
    # print(sorted(res))
    return sum(res)
 
def process(input: int, token: str):
    res = 0
    if token.isnumeric():
        res = append(input, token)
    elif token[0] == '*':
        res = mult(input, token)
    elif token[0] == '/':
        res = div(input, token)
    elif '->' in token:
        res = replace(input, token)
    elif token == 'oct':
        res = to_oct(input)
    else:
        res = bksp(input)
    return res if res <= 9999 else input

def append(input: int, token: str):
    token_int = int(token)
    if not input:
        return token_int
    return input * 10 + token_int

def mult(input: int, token: str):
    if not input:
        return input
    factor = int(token[1:])
    return input * factor

def div(input: int, token: str):
    if not input:
        return input
    factor = int(token[1:])
    return input // factor

def replace(input: int, token: str):
    from_digit, to_digit = map(int, token.split('->'))
    input_arr = to_arr(input)
    output_arr = [to_digit if digit == from_digit else digit for digit in input_arr]
    return to_num(output_arr)

def to_oct(input: int):
    if not input:
        return input
    num_oct_str = oct(input)[2:]
    return int(num_oct_str)

def bksp(input: int):
    return input // 10

# print(b('./example.txt'))
print(b('./input.txt'))