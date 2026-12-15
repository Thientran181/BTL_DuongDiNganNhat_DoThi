from bellman_ford import bellman_ford
from dijkstra import dijkstra_heap

INF = float("inf")


def johnson(n, adj):

    adj2 = [list(edges) for edges in adj]
    adj2.append([(v, 0) for v in range(n)])

    h, _, neg = bellman_ford(n + 1, adj2, n)
    if neg:
        return None, True

    adj_rw = [[(v, w + h[u] - h[v]) for v, w in adj[u]] for u in range(n)]

    D = []
    for u in range(n):
        d_new, _ = dijkstra_heap(n, adj_rw, u)
        row = [INF if d_new[v] == INF else d_new[v] - h[u] + h[v] for v in range(n)]
        D.append(row)

    return D, False




if __name__ == "__main__":
    from bellman_ford import build_adj
    from floyd_warshall import floyd_warshall

    n = 4
    adj = build_adj(n, [(0, 1, 4), (0, 2, 5), (2, 1, -3), (1, 3, 2)])
    D1, neg1 = johnson(n, adj)
    D2, _, _ = floyd_warshall(n, adj)
    print("D[0] (Johnson)        =", D1[0])
    print("D[0] (Floyd-Warshall) =", D2[0])
    print("Hai ma tran giong nhau:", D1 == D2)

    adj_b = build_adj(3, [(0, 1, 1), (1, 2, -2), (2, 1, -2)])
    D3, neg3 = johnson(3, adj_b)
    print("Do thi B: chu trinh am:", neg3)