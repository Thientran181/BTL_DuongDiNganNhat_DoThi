INF = float("inf")


def floyd_warshall(n, adj):

    D = [[INF] * n for _ in range(n)]
    nxt = [[-1] * n for _ in range(n)]
    for i in range(n):
        D[i][i] = 0
        nxt[i][i] = i
    for u in range(n):
        for v, w in adj[u]:
            if w < D[u][v]:
                D[u][v] = w
                nxt[u][v] = v

    for k in range(n):
        for i in range(n):
            if D[i][k] == INF:
                continue
            for j in range(n):
                if D[k][j] == INF:
                    continue
                if D[i][k] + D[k][j] < D[i][j]:
                    D[i][j] = D[i][k] + D[k][j]
                    nxt[i][j] = nxt[i][k]

    has_neg_cycle = any(D[i][i] < 0 for i in range(n))
    return D, nxt, has_neg_cycle


def get_path(nxt, i, j):

    if nxt[i][j] == -1:
        return []
    path = [i]
    while i != j:
        i = nxt[i][j]
        path.append(i)
    return path


if __name__ == "__main__":
    from bellman_ford import build_adj

    n = 5
    edges = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5), (3, 4, 3)]
    adj = build_adj(n, edges)

    D, nxt, neg = floyd_warshall(n, adj)
    print("D[0]          =", D[0])
    print("duong 0 -> 4  =", get_path(nxt, 0, 4))
    print("duong 4 -> 0  =", get_path(nxt, 4, 0))
    print("chu trinh am  =", neg)