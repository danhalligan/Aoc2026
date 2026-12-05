def find_pattern_length(seq):
    for length in range(1, len(seq) + 1):
        pattern = ["?"] * length
        for i, char in enumerate(seq):
            if char == "?":
                continue
            pos = i % length
            if pattern[pos] not in ("?", char):
                break
            pattern[pos] = char
        else:
            return length


data = open("in.txt").read().splitlines()
print("Part A:", sum(find_pattern_length(seq) for seq in data))

seq = "".join(data)
print("Part B:", find_pattern_length(seq))
