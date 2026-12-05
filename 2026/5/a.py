from collections import Counter, defaultdict
from functools import reduce
from itertools import chain, combinations, pairwise, product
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

def a(filename: str):
    with open(filename) as file:
        line = file.readline().rstrip('\n').split()
    tokens = [token[1:-1] for token in line]
    
    res = set()
    for repeat in range(4):
        for group in product(tokens, repeat=repeat):
            curr_num = reduce(process, group, 0)
            res.add(curr_num)
    # print(sorted(res))
    return sum(res)
 
def process(input: int, token: str):
    if token.isnumeric():
        return append(input, token)
    if token[0] == '*':
        return mult(input, token)
    if token[0] == '/':
        return div(input, token)
    if '->' in token:
        return replace(input, token)
    if token == 'oct':
        return to_oct(input)
    return bksp(input)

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

print(a('./example.txt'))
print(a('./input.txt'))