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
        if d[u] == INF:
            continue
        for v, w in adj[u]:
            if d[u] + w < d[v]:
                has_neg_cycle = True

    return d, trace, has_neg_cycle


def build_adj(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
    return adj


if __name__ == "__main__":
    adj_a = build_adj(4, [(0, 1, 4), (0, 2, 5), (2, 1, -3), (1, 3, 2)])
    d, trace, neg = bellman_ford(4, adj_a, 0)
    print("Do thi A:", d, trace, "chu trinh am:", neg)

    adj_b = build_adj(3, [(0, 1, 1), (1, 2, -2), (2, 1, -2)])
    d, trace, neg = bellman_ford(3, adj_b, 0)
    print("Do thi B: chu trinh am:", neg)