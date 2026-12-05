COLORS = "roygbv"


def travel(chars):
    pos = 0
    for c in chars:
        pos += (COLORS.index(c) - pos % 6) % 6 or 6
    return pos


def part_a(data):
    return travel(data)


def part_b(data):
    return travel(sorted(data, key="rvbgyo".index))


data = open("in.txt").read()

print("Part A:", part_a(data))
print("Part B:", part_b(data))
