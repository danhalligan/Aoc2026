from itertools import combinations


def parse(f):
    lines = open(f).read().splitlines()
    return {
        complex(x, y)
        for y, row in enumerate(lines)
        for x, cell in enumerate(row)
        if cell == "#"
    }


def count_squares(points, rotate=False):
    squares = set()
    for a, b in combinations(points, 2):
        v = (b - a) * 1j
        c, d = b + v, a + v
        if (rotate or v.real == 0 or v.imag == 0) and c in points and d in points:
            squares.add(frozenset((a, b, c, d)))

    return len(squares)


points = parse("in.txt")
print("Part A:", count_squares(points))
print("Part B:", count_squares(points, rotate=True))
