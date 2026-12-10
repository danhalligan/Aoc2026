import re
from math import isqrt


def expand(seed, start, length):
    """Read length characters from the 1-based start without building the word."""
    if len(seed) == 1:
        return seed * length

    def letter_at(pos):
        while pos >= len(seed):
            offset = pos - len(seed)
            # Block i begins after 1 + ... + i appended letters.
            i = (isqrt(8 * offset + 1) - 1) // 2
            within_block = offset - i * (i + 1) // 2
            # Block i copies positions 2*i, 2*i-1, ..., i of the earlier word.
            pos = 2 * i - within_block
        return seed[pos]

    return "".join(letter_at(pos) for pos in range(start - 1, start - 1 + length))


with open("in.txt") as f:
    lines = f.read().splitlines()
seed = re.match(r"Seed: (\w+)", lines[0]).group(1)
start = int(re.match(r"Password start: (\w+)", lines[1]).group(1))
length = int(re.match(r"Password length: (\w+)", lines[2]).group(1))

print("Part A:", expand(seed, start, length))
print("Part B:", expand(seed, start + 100_000_000_000_000, length))
