from collections import deque
from heapq import heappop, heappush
from itertools import count
from math import prod

DIRECTIONS = (-1, 1, -1j, 1j)


def parse(data):
    return {
        complex(i, j): char
        for i, line in enumerate(data.splitlines())
        for j, char in enumerate(line)
    }


def bfs(grid, starts):
    distances = dict.fromkeys(starts, 0)
    queue = deque(distances)
    while queue:
        pos = queue.popleft()
        for direction in DIRECTIONS:
            neighbor = pos + direction
            if grid.get(neighbor, "#") != "#" and neighbor not in distances:
                distances[neighbor] = distances[pos] + 1
                queue.append(neighbor)
    return distances


def a_star(grid):
    starts = tuple(pos for pos, char in grid.items() if char == "@")
    if not starts:
        return 0

    goals = [pos for pos, char in grid.items() if char == "S"]
    distances = bfs(grid, goals)

    if any(pos not in distances for pos in starts):
        raise ValueError("A starting position cannot reach any goal")

    # Every piece needs at least its own distance to a goal, even when moving together.
    def heuristic(positions):
        return max(distances[pos] for pos in positions)

    serial = count()
    pending = [(heuristic(starts), 0, next(serial), starts)]
    best = {starts: 0}
    while pending:
        estimate, negative_distance, _, state = heappop(pending)
        distance = -negative_distance
        if best.get(state) != distance:
            continue
        if estimate == distance:
            return distance
        for direction in DIRECTIONS:
            neighbor = tuple(
                pos + direction if grid.get(pos + direction, "#") != "#" else pos
                for pos in state
            )
            next_distance = distance + 1
            if next_distance >= best.get(neighbor, float("inf")):
                continue
            best[neighbor] = next_distance
            heappush(
                pending,
                (
                    next_distance + heuristic(neighbor),
                    -next_distance,
                    next(serial),
                    neighbor,
                ),
            )

    raise ValueError("No sequence of moves reaches all goals")


def calc_distances(grid):
    starts = [pos for pos, char in grid.items() if char == "@"]
    ends = [pos for pos, char in grid.items() if char == "S"]
    tot = 0
    for start in starts:
        distances = bfs(grid, [start])
        distances = min(distances.get(end) for end in ends if end in distances)
        tot += distances
    return tot


regions = open("in.txt").read().split("\n\n")
parsed_regions = [parse(region) for region in regions]

result = [calc_distances(region) for region in parsed_regions]
print("Part A:", prod(result))

result = [a_star(region) for region in parsed_regions]
print("Part B:", prod(result))
