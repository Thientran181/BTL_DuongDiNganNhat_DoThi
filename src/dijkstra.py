INF = float('inf')

def dijkstra(n, adj, s):
    d = [INF] * n
    done = [False] * n
    trace = [-1] * n
    d[s] = 0

    for _ in range(n):
        u = -1
        for v in range(n):
            if not done[v] and (u == -1 or d[v] < d[u]):
                u = v
        if u == -1 or d[u] == INF:
            break
        done[u] = True

        for v, w in adj[u]:
            if d[u] + w < d[v]:
                d[v] = d[u] + w
                trace[v] = u
    return d, trace


if __name__ == "__main__":
    n = 5
    adj = [[] for _ in range(n)]
    edges = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5), (3, 4, 3)]
    for u, v, w in edges:
        adj[u].append((v, w))

    d, trace = dijkstra(n, adj, 0)
    print("d     =", d)
    print("trace =", trace)