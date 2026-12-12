def parse_room(lines):
    return {
        complex(r, c): x
        for r, l in enumerate(lines)
        for c, x in enumerate(l)
        if x != "#"
    }


def bfs(grid, adj, starts):
    dist = {}
    todo = [(u, 0) for u in starts]

    for u, cost in todo:
        if u in dist and cost >= dist[u]:
            continue
        z, d, dist[u] = *u, cost
        if z + d in grid:
            todo.append(((z + d, -d), cost + 1))
        for e, w in adj[grid[z]][d].items():
            todo.append(((z, e), cost + w))

    return dist


rec, mun = {}, {}

for chunk in open("in.txt").read().split('Room "')[1:]:
    head, *lines = chunk.split()
    N = len(lines[0])

    rec[head[0]] = parse_room(lines[:N])
    mun[head[0]] = parse_room(lines[N:])


DIR = L, R, U, D = -1j, 1j, -1, 1

adj = {".": {d: {e: 0 for e in DIR} for d in DIR}}

for rooms in [mun] + [rec] * 9:
    center = N // 2 * (1 + 1j)
    doors = {d: (center + d * (N // 2), d) for d in DIR}
    next = {}

    for k, room in rooms.items():
        next[k] = {}

        for d, start in doors.items():
            dist = bfs(room, adj, [start])
            next[k][d] = {e: dist[u] for e, u in doors.items() if d != e and u in dist}

    adj = next

print(adj["T"][L][R])
