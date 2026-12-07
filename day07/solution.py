from sympy import Eq, linsolve, symbols


def locate(name, rules):
    "Locate the coordinates of the given name based on the rules."
    match rules[name].split():
        case ["at", point]:
            x, y = map(int, point.split(","))
            return x, y
        case [offset, "from", ref]:
            x, y = locate(ref, rules)
            dx, dy = map(int, offset.split(","))
            return x + dx, y + dy
        case ["between", a, "and", b]:
            ax, ay = locate(a, rules)
            bx, by = locate(b, rules)
            return (ax + bx) // 2, (ay + by) // 2
        case _:
            raise ValueError(f"Unrecognized clue: {name} is {rules[name]}")


def coordinates(name):
    return symbols(f"{name}_x {name}_y")


def clue_equations(line):
    """Convert a clue line into a pair of equations.
    One for the x-coordinate and one for the y-coordinate."""
    name, rule = line.split(" is ", 1)
    x, y = coordinates(name)
    match rule.split():
        case ["at", point]:
            px, py = map(int, point.split(","))
            return Eq(x, px), Eq(y, py)
        case [offset, "from", ref]:
            dx, dy = map(int, offset.split(","))
            rx, ry = coordinates(ref)
            return Eq(x, rx + dx), Eq(y, ry + dy)
        case ["between", a, "and", b]:
            ax, ay = coordinates(a)
            bx, by = coordinates(b)
            return Eq(2 * x, ax + bx), Eq(2 * y, ay + by)
        case _:
            raise ValueError(f"Unrecognized clue: {line}")


def part_a(lines):
    rules = dict(line.split(" is ", 1) for line in lines)
    return locate("SHOVEL", rules)


def part_b(lines):
    equations = [eq for line in lines for eq in clue_equations(line)]
    unknowns = sorted({s for eq in equations for s in eq.free_symbols}, key=str)
    solutions = linsolve(equations, unknowns)
    if not solutions:
        raise ValueError("The clues have no consistent solution")
    known = dict(zip(unknowns, next(iter(solutions))))
    x, y = coordinates("X")
    return known[x], known[y]


if __name__ == "__main__":
    lines = open("in.txt").read().splitlines()
    x, y = part_a(lines)
    print(f"Part A: {x},{y}")

    x, y = part_b(lines)
    print(f"Part B: {x},{y}")
