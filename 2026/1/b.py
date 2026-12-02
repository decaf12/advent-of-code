from collections import Counter

def b(filename: str):
    counter = Counter()
    with open(filename) as file:
        while line := file.readline():
            counter[int(line)] += 1
    (num1, _), (num2, _), (num3, _) = list(counter.most_common())[-3:]
    return num1 * num2 * num3


print(b('./example.txt'))
print(b('./input.txt'))