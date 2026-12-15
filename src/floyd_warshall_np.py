import numpy as np


def floyd_warshall_np(n, adj):

    D = np.full((n, n), np.inf)
    np.fill_diagonal(D, 0)
    for u in range(n):
        for v, w in adj[u]:
            if w < D[u, v]:
                D[u, v] = w

    for k in range(n):
        D = np.minimum(D, D[:, k, None] + D[None, k, :])

    has_neg_cycle = bool((np.diag(D) < 0).any())
    return D, has_neg_cycle



if __name__ == "__main__":
    from bellman_ford import build_adj
    from floyd_warshall import floyd_warshall

    n = 5
    edges = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5), (3, 4, 3)]
    adj = build_adj(n, edges)

    D_np, neg = floyd_warshall_np(n, adj)
    D_py, _, _ = floyd_warshall(n, adj)

    print("D[0] (NumPy)   =", D_np[0].tolist())
    print("D[0] (Python)  =", D_py[0])
    print("Hai ma tran giong nhau:", D_np.tolist() == D_py)
    print("chu trinh am   =", neg)