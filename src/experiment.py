import math
import csv
import os
import time

from all_pairs import all_pairs_dijkstra
from floyd_warshall import floyd_warshall
from floyd_warshall_np import floyd_warshall_np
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
    D_np, _ = floyd_warshall_np(n, adj)
    assert D_fw == D_dj, "Floyd-Warshall (Python) khac n lan Dijkstra!"
    assert D_np.tolist() == D_dj, "Floyd-Warshall (NumPy) khac n lan Dijkstra!"

    t_fw = measure(lambda: floyd_warshall(n, adj), repeats)
    t_np = measure(lambda: floyd_warshall_np(n, adj), repeats)
    t_dj = measure(lambda: all_pairs_dijkstra(n, adj), repeats)
    return density(n, m), t_fw, t_np, t_dj


def sweep(n, m_list, repeats, out_name):
    out_dir = os.path.join(os.path.dirname(__file__), "..", "results")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, out_name)

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["n", "m", "rho", "fw_python_ms", "fw_numpy_ms",
                         "n_dijkstra_ms", "nhanh_hon (NumPy vs Dijkstra)"])
        for m in m_list:
            rho, t_fw, t_np, t_dj = run_one(n, m, repeats=repeats)
            faster = "Floyd-Warshall (NumPy)" if t_np < t_dj else "n lan Dijkstra"
            writer.writerow([n, m, round(rho, 4), round(t_fw, 1), round(t_np, 1),
                             round(t_dj, 1), faster])
            print(f"n={n} m={m} rho={rho:.3f} | FW-Py={t_fw:.1f} ms | "
                  f"FW-NumPy={t_np:.1f} ms | Dijkstra={t_dj:.1f} ms | {faster}")
    print("Da luu:", os.path.abspath(out_path))

K_LIST = [0.5, 1, 1.25, 1.5, 1.75, 2, 2.5, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 100, 150, 250, 399]


def run_fast(n, m, repeats=5, seed=0):
    adj = random_graph(n, m, seed=seed)

    D_dj = all_pairs_dijkstra(n, adj)
    D_np, _ = floyd_warshall_np(n, adj)
    assert D_np.tolist() == D_dj, "Floyd-Warshall (NumPy) khac n lan Dijkstra!"

    t_np = measure(lambda: floyd_warshall_np(n, adj), repeats)
    t_dj = measure(lambda: all_pairs_dijkstra(n, adj), repeats)
    return density(n, m), t_np, t_dj


def find_threshold(n, repeats=5):
    for k in K_LIST:
        m = round(k * n)
        if m > n * (n - 1):
            break
        rho, t_np, t_dj = run_fast(n, m, repeats)
        if t_np < t_dj:
            return m, rho, t_np, t_dj
    return None


def threshold_table(n_list, repeats, out_name):
    out_dir = os.path.join(os.path.dirname(__file__), "..", "results")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, out_name)

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["n", "m_nguong", "rho_nguong", "m_chia_n",
                         "c = m*log2(n)/n^2", "fw_numpy_ms", "n_dijkstra_ms"])
        for n in n_list:
            res = find_threshold(n, repeats)
            if res is None:
                print(f"n={n}: khong tim thay nguong trong cac gia tri k da thu")
                writer.writerow([n, "khong tim thay"])
                continue
            m, rho, t_np, t_dj = res
            c = m * math.log2(n) / n ** 2
            writer.writerow([n, m, round(rho, 4), round(m / n, 2), round(c, 3),
                             round(t_np, 1), round(t_dj, 1)])
            print(f"n={n} | m*={m} (m/n={m / n:.2f}) | rho*={rho:.4f} | "
                  f"c={c:.3f} | NumPy={t_np:.1f} ms | Dijkstra={t_dj:.1f} ms")
    print("Da luu:", os.path.abspath(out_path))


if __name__ == "__main__":
    # n = 100
    # m_list = [100, 200, 300, 400, 500, 750, 1000, 1500, 2000, 3000, 5000, 9900]
    # sweep(n, m_list, repeats=3, out_name="sweep_n100_numpy.csv")

    threshold_table([50, 100, 200, 400], repeats=5, out_name="threshold.csv")