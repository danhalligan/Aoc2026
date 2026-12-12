import re


def solve(acc, lines):
    for line in lines:
        line = re.sub(r"acc = ", "", line)
        if re.match(r".+ if .+", line):
            line += " else acc"
        acc = eval(line)
    return acc


def reverse(output, line):
    low, high = output
    if match := re.fullmatch(r"acc = acc \+ (-?\d+)", line):
        amount = int(match.group(1))
        output = (low - amount, high - amount)
    elif match := re.fullmatch(r"acc = (-?\d+) - acc", line):
        amount = int(match.group(1))
        output = (amount - high, amount - low)
    else:
        raise ValueError(f"Unknown instruction: {line}")
    return output


def count_inputs(lines, target):
    output = [(target, target)]
    for line in reversed(lines):
        condition = re.fullmatch(r"(.+) if acc ([<>]) (-?\d+)", line)
        instruction = condition.group(1) if condition else line
        new_output = []
        for low, high in output:
            a, b = reverse((low, high), instruction)
            if condition:
                direction = condition.group(2)
                value = int(condition.group(3))
                if direction == "<":
                    b = min(b, value - 1)
                    skipped = (max(low, value), high)
                else:
                    a = max(a, value + 1)
                    skipped = (low, min(high, value))
                if skipped[0] <= skipped[1]:
                    new_output.append(skipped)
            if a <= b:
                new_output.append((a, b))

        output = []
        for low, high in sorted(new_output):
            if output and low <= output[-1][1] + 1:
                previous_low, previous_high = output[-1]
                output[-1] = (previous_low, max(previous_high, high))
            else:
                output.append((low, high))

    return sum(high - low + 1 for low, high in output)


lines = open("in.txt").read().splitlines()
print("Part A:", solve(2026, lines))
print("Part B:", count_inputs(lines, 2026))
