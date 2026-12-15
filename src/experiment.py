import csv
import os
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


def sweep(n, m_list, repeats, out_name):
    out_dir = os.path.join(os.path.dirname(__file__), "..", "results")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, out_name)

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["n", "m", "rho", "floyd_warshall_ms", "n_dijkstra_ms", "nhanh_hon"])
        for m in m_list:
            rho, t_fw, t_dj = run_one(n, m, repeats=repeats)
            faster = "Floyd-Warshall" if t_fw < t_dj else "n lan Dijkstra"
            writer.writerow([n, m, round(rho, 4), round(t_fw, 1), round(t_dj, 1), faster])
            print(f"n={n} m={m} rho={rho:.3f} | FW={t_fw:.1f} ms | Dijkstra={t_dj:.1f} ms | {faster}")
    print("Da luu:", os.path.abspath(out_path))

if __name__ == "__main__":
    n = 100
    m_list = [200, 500, 1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 9900]
    sweep(n, m_list, repeats=3, out_name="sweep_n100.csv")