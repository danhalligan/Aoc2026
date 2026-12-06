from collections import defaultdict, deque


# The graph forms an exact grid.
# Central nodes have 4 neighbours, edges have 3 and corners have 2.
# Find the central node by repeatedly dropping all edges and corners
def part_a(g):
    """Find the central node of the grid by recursively removing edges and corners."""
    remaining = {node: nbs.copy() for node, nbs in g.items()}
    while len(remaining) > 1:
        drop = {node for node, nbs in remaining.items() if len(nbs) < 4}
        for node in drop:
            del remaining[node]
        for nbs in remaining.values():
            nbs.difference_update(drop)

    return next(iter(remaining))


def distances(graph, start):
    """Shortest distances from start node to all other nodes in the graph."""
    result = {start: 0}
    q = deque([start])
    while q:
        node = q.popleft()
        for nb in graph[node]:
            if nb not in result:
                result[nb] = result[node] + 1
                q.append(nb)
    return result


def assign_positions(g):
    """Assign (x, y) positions to nodes based on distances from two adjacent corners."""
    corners = [node for node, neighbors in g.items() if len(neighbors) == 2]

    d1 = distances(g, corners[0])
    adjacent = min(corners[1:], key=lambda node: d1[node])
    side = d1[adjacent]
    d2 = distances(g, adjacent)

    return {
        node: (
            (d1[node] - d2[node] + side) // 2,
            d1[node] - (d1[node] - d2[node] + side) // 2,
        )
        for node in g
    }


def orient(coordinate, rotations, flip):
    """Rotate and optionally flip a coordinate based on the given parameters."""
    x, y = coordinate
    for _ in range(rotations):
        x, y = y, -x
    return (-x if flip else x, y)


def offset_positions(positions, dx, dy):
    """Apply an offset to all positions."""
    return {p: (x + dx, y + dy) for p, (x, y) in positions.items()}


def align_positions(positions, targets):
    """Align the positions of all nodes with the known target positions by trying all rotations and flips."""
    for rotations in range(4):
        for flip in (False, True):
            oriented = {
                light: orient(coordinate, rotations, flip)
                for light, coordinate in positions.items()
            }
            dx = targets["1"][0] - oriented["1"][0]
            dy = targets["1"][1] - oriented["1"][1]
            aligned = offset_positions(oriented, dx, dy)
            if all(aligned[light] == target for light, target in targets.items()):
                return aligned
    raise ValueError("No grid orientation matches the known light positions")


def part_b(g):
    """Find the position of the light '2026' after aligning the grid with known targets."""
    positions = assign_positions(g)
    targets = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    positions = align_positions(positions, targets)
    return ",".join(map(str, positions["2026"]))


if __name__ == "__main__":
    data = open("in.txt").read().splitlines()
    g = defaultdict(set)
    for line in data:
        s, ends = line.split("-")
        for e in ends.split(","):
            g[s].add(e)
            g[e].add(s)

    print("Part A:", part_a(g))
    print("Part B:", part_b(g))
