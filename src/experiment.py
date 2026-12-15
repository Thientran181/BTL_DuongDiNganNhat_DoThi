import time

from all_pairs import all_pairs_dijkstra
from floyd_warshall import floyd_warshall
from graph_gen import density, random_graph


def measure(func, repeats):
    total = 0.0
    for _ in range(repeats):
        start = time.perf_counter()
        func()
        total += time.perf_counter() - start
    return total / repeats * 1000


def run_one(n, m, repeats=3, seed=0):

    adj = random_graph(n, m, seed=seed)

    D_fw, _, _ = floyd_warshall(n, adj)
    D_dj = all_pairs_dijkstra(n, adj)
    assert D_fw == D_dj, "Hai thuat toan cho ket qua khac nhau!"

    t_fw = measure(lambda: floyd_warshall(n, adj), repeats)
    t_dj = measure(lambda: all_pairs_dijkstra(n, adj), repeats)
    return density(n, m), t_fw, t_dj




if __name__ == "__main__":
    n = 100
    for m in (500, 9000):
        rho, t_fw, t_dj = run_one(n, m, repeats=3)
        print(f"n={n} m={m} rho={rho:.3f} | "
              f"Floyd-Warshall={t_fw:.1f} ms | n lan Dijkstra={t_dj:.1f} ms")