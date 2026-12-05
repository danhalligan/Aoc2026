from collections import Counter
from math import prod


def part_a(data):
    c = Counter(data)
    return prod(int(x[0]) for x in c.most_common(3))


def part_b(data):
    c = Counter(data)
    return prod(int(x[0]) for x in c.most_common()[-3:])


data = open("in.txt").read().splitlines()

print("Part A:", part_a(data))
print("Part B:", part_b(data))
