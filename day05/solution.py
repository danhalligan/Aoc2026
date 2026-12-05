from functools import reduce
import re
from itertools import product


def op(display, value):
    if re.match(r"^\d$", value):
        new = value if display == "0" else display + value
    elif re.match(r"^\*\d$", value):
        new = str(int(display) * int(value[1:]))
    elif re.match(r"^/\d$", value):
        new = str(int(display) // int(value[1:]))
    elif re.match(r"^\d->\d$", value):
        a, b = value.split("->")
        new = display.replace(a, b)
    elif value == "oct":
        new = oct(int(display))[2:]
    elif value == "bksp":
        new = display[:-1] or "0"
    return new if len(new) <= 4 else display


def part_a(btns):
    displays = set()
    for i in range(4):
        displays.update(reduce(op, p, "0") for p in product(btns, repeat=i))
    return sum(map(int, displays))


def part_b(btns):
    pending = ["0"]
    visited = {"0"}
    while pending:
        display = pending.pop()
        for btn in btns:
            new = op(display, btn)
            if new not in visited:
                visited.add(new)
                pending.append(new)
    return sum(map(int, visited))


data = open("in.txt").read()
btns = re.findall(r"\[(.*?)\]", data)

print("Part A:", part_a(btns))
print("Part B:", part_b(btns))
