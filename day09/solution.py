from itertools import combinations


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


def follow_chain(links, start, nxt):
    """Follow forced wires until the chain closes or reaches another choice."""
    path = [start]
    while nxt != start and len(links[nxt]) == 2:
        a, b = links[nxt]
        previous = path[-1]
        path.append(nxt)
        nxt = b if a == previous else a
    path.append(nxt)
    return path


def remove_edges(links, edges):
    for p, q in edges:
        links[p] = links[p] - {q}
        links[q] = links[q] - {p}


def prune_edges(links):
    """Remove impossible edges until stable; return False on a contradiction."""
    while True:
        cuts = []
        choices = []
        for p, neighbors in links.items():
            if len(neighbors) < 2:
                return False
            if len(neighbors) == 2:
                continue
            choices.append(p)
            forced = {q for q in neighbors if len(links[q]) == 2}
            if len(forced) > 2:
                return False
            if len(forced) == 2:
                cuts.extend((p, q) for q in neighbors - forced)

        if not cuts:
            for p in choices:
                for q in links[p]:
                    if len(links[q]) != 2:
                        continue
                    end = follow_chain(links, p, q)[-1]
                    if end == p:
                        return False
                    if end in links[p]:
                        # Joining the ends would seal this chain off from the board.
                        cuts.append((p, end))
        if not cuts:
            return True
        remove_edges(links, cuts)


def find_path(graph, start):
    """Return a closed loop through every non-wall cell, without changing the grid."""
    if graph.get(start, "#") == "#":
        raise ValueError(f"No path can start at {start}")

    ports = {
        p: DIRECTIONS if c == "." else WIRES[c] for p, c in graph.items() if c != "#"
    }
    links = {
        p: frozenset(p + d for d in directions if -d in ports.get(p + d, ()))
        for p, directions in ports.items()
    }
    pending = [links]
    while pending:
        links = pending.pop()
        if not prune_edges(links):
            continue
        choices = (p for p in links if len(links[p]) > 2)
        p = min(choices, key=lambda p: len(links[p]), default=None)
        if p is None:
            path = follow_chain(links, start, next(iter(links[start])))
            if len(path) == len(links) + 1:
                return path
            continue
        for pair in combinations(links[p], 2):
            branch = links.copy()
            remove_edges(branch, ((p, q) for q in links[p].difference(pair)))
            pending.append(branch)
    raise ValueError("No path found")


def complete_grid(g, path):
    shapes = {frozenset(ends): wire for wire, ends in WIRES.items()}
    for i, pos in enumerate(path[:-1]):
        previous = path[i - 1] if i else path[-2]
        g[pos] = shapes[frozenset((previous - pos, path[i + 1] - pos))]
    return g


if __name__ == "__main__":
    with open("in.txt") as f:
        g = parse(f)
    infer_wires(g)
    print("Part A:", score_grid(g))
    path = find_path(g, 1)
    print("Part B:", score_grid(complete_grid(g, path)))
