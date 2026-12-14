INF = float('inf')

def bellman_ford(n, adj, s):
    d = [INF] * n
    trace = [-1] * n
    d[s] = 0

    for _ in range(n - 1):
        changed = False
        for u in range(n):
            if d[u] == INF:
                continue
            for v, w in adj[u]:
                if d[u] + w < d[v]:
                    d[v] = d[u] + w
                    trace[v] = u
                    changed = True
        if not changed:
            break

    has_neg_cycle = False
    for u in range(n):
        if d[u] != INF:
            continue
        for v, w in adj[u]:
            if d[u] + w < d[v]:
                has_neg_cycle = True

    return d, has_neg_cycle, has_neg_cycle