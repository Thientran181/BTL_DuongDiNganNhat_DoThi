import csv
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

RESULTS = os.path.join(os.path.dirname(__file__), "..", "results")


def plot_sweep(csv_name, out_name):
    with open(os.path.join(RESULTS, csv_name), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    n = int(rows[0]["n"])
    rho = [float(r["rho"]) for r in rows]
    fw_py = [float(r["fw_python_ms"]) for r in rows]
    fw_np = [float(r["fw_numpy_ms"]) for r in rows]
    dj = [float(r["n_dijkstra_ms"]) for r in rows]

    fig, ax = plt.subplots(figsize=(8, 5), dpi=150)
    ax.plot(rho, fw_py, marker="o", label="Floyd–Warshall (Python)")
    ax.plot(rho, fw_np, marker="s", label="Floyd–Warshall (NumPy)")
    ax.plot(rho, dj, marker="^", label="n lần Dijkstra (heap)")

    idx = next((i for i in range(len(rho)) if fw_np[i] < dj[i]), None)
    if idx is not None and idx > 0:
        ax.axvspan(rho[idx - 1], rho[idx], color="gray", alpha=0.2, label="Vùng ngưỡng ρ*")

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("Mật độ ρ = m / (n(n − 1))")
    ax.set_ylabel("Thời gian chạy (ms)")
    ax.set_title(f"Thời gian chạy theo mật độ đồ thị (n = {n})")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
    fig.tight_layout()

    out_path = os.path.join(RESULTS, out_name)
    fig.savefig(out_path)
    print("Da luu:", os.path.abspath(out_path))


if __name__ == "__main__":
    plot_sweep("sweep_n100_numpy.csv", "hinh2_thoi_gian_theo_mat_do.png")