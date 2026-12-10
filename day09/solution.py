def parse(f):
    return {
        complex(i, j): char
        for i, line in enumerate(f.read().splitlines())
        for j, char in enumerate(line)
    }


def score_grid(g):
    scores = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    total_score = 0
    for pos, char in g.items():
        height, width = int(pos.real), int(pos.imag)
        if char in scores:
            total_score += scores[char] * (1 + width * 1000 + height)
    return total_score


def print_grid(g):
    min_i = int(min(pos.real for pos in g))
    max_i = int(max(pos.real for pos in g))
    min_j = int(min(pos.imag for pos in g))
    max_j = int(max(pos.imag for pos in g))
    for i in range(min_i, max_i + 1):
        line = ""
        for j in range(min_j, max_j + 1):
            line += g.get(complex(i, j), " ")
        print(line)


UP, DOWN, LEFT, RIGHT = -1, 1, -1j, 1j
DIRECTIONS = (UP, DOWN, LEFT, RIGHT)
WIRES = {
    "F": (DOWN, RIGHT),
    "7": (DOWN, LEFT),
    "L": (UP, RIGHT),
    "J": (UP, LEFT),
    "-": (LEFT, RIGHT),
    "|": (UP, DOWN),
}


def possible_wires(pos, g):
    options = list(WIRES) if g[pos] == "." else [g[pos]]
    for direction in DIRECTIONS:
        neighbor = g.get(pos + direction, "#")
        if neighbor == ".":
            continue
        connects = neighbor != "#" and -direction in WIRES[neighbor]
        options = [wire for wire in options if (direction in WIRES[wire]) == connects]
    return options


def infer_wires(g):
    """Fill locally forced wires in place, leaving ambiguous cells as dots."""
    pending = {pos for pos, char in g.items() if char != "#"}
    while pending:
        pos = pending.pop()
        options = possible_wires(pos, g)
        if not options:
            raise ValueError(f"No compatible wire at {pos}")
        if g[pos] == "." and len(options) == 1:
            g[pos] = options[0]
            pending.update(pos + d for d in DIRECTIONS if g.get(pos + d) == ".")


def remaining_connected(start, visited, remaining, neighbors):
    """Can the proposed next cell reach every remaining cell via compatible wires?"""
    seen = {start}
    pending = [start]
    while pending:
        pos = pending.pop()
        for nxt in neighbors(pos):
            if nxt not in visited and nxt not in seen and pos in neighbors(nxt):
                seen.add(nxt)
                pending.append(nxt)
    return len(seen) == remaining


def find_path(graph, start):
    """Return a closed loop through every non-wall cell, without changing the grid."""
    if graph.get(start, "#") == "#":
        raise ValueError(f"No path can start at {start}")

    grid = graph.copy()
    target = sum(char != "#" for char in grid.values())
    exits = {}

    def neighbors(pos):
        if pos not in exits:
            exits[pos] = {pos + d for w in possible_wires(pos, grid) for d in WIRES[w]}
        return exits[pos]

    def set_wire(pos, wire):
        if grid[pos] != wire:
            grid[pos] = wire
            exits.pop(pos, None)
            for d in DIRECTIONS:
                exits.pop(pos + d, None)

    def moves(pos, previous):
        for wire in possible_wires(pos, grid):
            first, second = WIRES[wire]
            # At the start either orientation traces the same loop in reverse.
            if previous is None or previous == pos + second:
                yield wire, pos + first
            elif previous == pos + first:
                yield wire, pos + second

    path = [start]
    visited = {start}
    stack = [moves(start, None)]
    # n_missing = sum(1 for char in g.values() if char == ".")
    while stack:
        pos = path[-1]
        # print(len(path) / n_missing)
        for wire, next_pos in stack[-1]:
            if next_pos == start and len(path) == target:
                return path + [start]
            if next_pos in visited:
                continue
            set_wire(pos, wire)
            if any(
                not neighbors(pos + d) for d in DIRECTIONS if grid.get(pos + d) == "."
            ):
                continue
            # After the first move, a fixed wire is a leaf of the remaining graph:
            # its incoming neighbor was already visited, so removing it cannot split it.
            if (pos == start or graph[pos] == ".") and not remaining_connected(
                next_pos, visited, target - len(visited), neighbors
            ):
                continue
            path.append(next_pos)
            visited.add(next_pos)
            stack.append(moves(next_pos, pos))
            break
        else:
            set_wire(pos, graph[pos])
            visited.remove(path.pop())
            stack.pop()
    raise ValueError("No path found")


def complete_grid(g, path):
    for i in range(len(path) - 1):
        pos = path[i]
        next_pos = path[i + 1]
        options = possible_wires(pos, g)
        for wire in options:
            first, second = WIRES[wire]
            if (pos + first == next_pos) or (pos + second == next_pos):
                g[pos] = wire
                break
    return g


with open("in.txt") as f:
    g = parse(f)
infer_wires(g)
print("Part A:", score_grid(g))
path = find_path(g, 1)
g = complete_grid(g, path)
print("Part B:", score_grid(g))
