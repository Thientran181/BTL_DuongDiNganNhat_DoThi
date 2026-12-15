from dijkstra import dijkstra_heap


def all_pairs_dijkstra(n, adj):
    D = []
    for s in range(n):
        d, _ = dijkstra_heap(n, adj, s)
        D.append(d)
    return D




if __name__ == "__main__":
    from bellman_ford import build_adj
    from floyd_warshall import floyd_warshall

    n = 5
    edges = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5), (3, 4, 3)]
    adj = build_adj(n, edges)

    D1 = all_pairs_dijkstra(n, adj)
    D2, _, _ = floyd_warshall(n, adj)

    print("D[0] (n lan Dijkstra) =", D1[0])
    print("D[0] (Floyd-Warshall) =", D2[0])
    print("Hai ma tran giong nhau:", D1 == D2)