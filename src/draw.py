import argparse
import math
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

from bellman_ford import bellman_ford
from dijkstra import dijkstra_heap
from floyd_warshall import floyd_warshall, get_path
from graph_io import format_dist, read_graph
from johnson import johnson

MAX_DOC_DUOC = 20
ALGOS = {"dijkstra": "Dijkstra", "bellman-ford": "Bellman-Ford",
         "floyd": "Floyd-Warshall", "johnson": "Johnson"}


def circle_layout(n):
    return [(2 * math.cos(math.pi - 2 * math.pi * i / n),
             2 * math.sin(math.pi - 2 * math.pi * i / n)) for i in range(n)]


def layered_layout(n, adj, source):
    depth = {source: 0}
    queue = [source]
    for u in queue:
        for v, _ in adj[u]:
            if v not in depth:
                depth[v] = depth[u] + 1
                queue.append(v)
    last = max(depth.values()) + 1
    columns = [[] for _ in range(last + 1)]
    for v in range(n):
        columns[depth.get(v, last)].append(v)  # dinh khong den duoc nam cot cuoi
    columns = [c for c in columns if c]

    near = [set() for _ in range(n)]
    for u in range(n):
        for v, _ in adj[u]:
            near[u].add(v)
            near[v].add(u)

    pos = {}

    def place(column):
        for i, v in enumerate(column):
            pos[v] = ((len(column) - 1) / 2 - i) * 1.6

    for column in columns:
        place(column)
    # keo moi dinh ve gan cac dinh ke de giam canh cat nhau
    for sweep in range(6):
        for column in columns if sweep % 2 == 0 else columns[::-1]:
            column.sort(key=lambda v: -sum(pos[x] for x in near[v]) / len(near[v]) if near[v] else 0)
            place(column)

    x = {v: i * 1.5 for i, column in enumerate(columns) for v in column}
    return [(x[v], pos[v]) for v in range(n)]


def curve_point(a, b, rad, t):
    bend = 2 * t * (1 - t) * rad
    return (a[0] + (b[0] - a[0]) * t + (b[1] - a[1]) * bend,
            a[1] + (b[1] - a[1]) * t - (b[0] - a[0]) * bend)


def choose_bend(pos, u, v, base):
    others = [p for i, p in enumerate(pos) if i not in (u, v)]
    for rad in (base, 0.3, -0.3, 0.5, -0.5):
        points = [curve_point(pos[u], pos[v], rad, k / 40) for k in range(41)]
        if all(math.dist(p, q) > 0.25 for p in points for q in others):
            return rad
    return base


def tight_tree(n, adj, source, d):
    tree, seen, queue = set(), {source}, [source]
    for u in queue:
        for v, w in adj[u]:
            if v not in seen and math.isclose(d[u] + w, d[v], abs_tol=1e-9):
                seen.add(v)
                queue.append(v)
                tree.add((u, v))
    return tree


def shortest_tree(n, adj, source, algo):
    neg = False
    if algo == "dijkstra":
        if any(w < 0 for edges in adj for _, w in edges):
            raise ValueError("Dijkstra khong dung duoc voi trong so am, "
                             "hay chon bellman-ford")
        d, trace = dijkstra_heap(n, adj, source)
    elif algo == "bellman-ford":
        d, trace, neg = bellman_ford(n, adj, source)
    elif algo == "floyd":
        D, nxt, neg = floyd_warshall(n, adj)
    else:
        D, neg = johnson(n, adj)

    if neg:
        print("Canh bao: co chu trinh am, khong to duong di ngan nhat.")
        return set(), None

    if algo in ("dijkstra", "bellman-ford"):
        return {(u, v) for v, u in enumerate(trace) if u != -1}, d
    if algo == "floyd":
        tree = set()
        for t in range(n):
            path = get_path(nxt, source, t)
            tree.update(zip(path, path[1:]))
        return tree, D[source]
    return tight_tree(n, adj, source, D[source]), D[source]


def collect_edges(adj, undirected):
    best = {}
    for u, edges in enumerate(adj):
        for v, w in edges:
            if u != v:
                best[u, v] = min(w, best.get((u, v), w))

    if not undirected:
        return {e: format_dist(w) for e, w in best.items()}

    labels = {}
    for (u, v), w in best.items():
        a, b = sorted((u, v))
        other = best.get((v, u))
        if other is None or other == w:
            labels[a, b] = format_dist(w)
        else:
            labels[a, b] = (f"{a}→{b}: {format_dist(best[a, b])}\n"
                            f"{b}→{a}: {format_dist(best[b, a])}")
    return labels


def distance_to_segment(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def label_spot(pos, edges, u, v, rad):
    others = [(pos[a], pos[b]) for a, b in edges if {a, b} != {u, v}]
    dx, dy = pos[v][0] - pos[u][0], pos[v][1] - pos[u][1]
    length = math.hypot(dx, dy)
    nx, ny = -dy / length, dx / length
    if rad:  # canh cong: dat nhan phia ngoai duong cong
        side = -1 if rad > 0 else 1
    else:
        side = 1 if ny > 1e-9 or (abs(ny) <= 1e-9 and nx < 0) else -1

    def point(t):
        x, y = curve_point(pos[u], pos[v], rad, t)
        return x + side * nx * 0.15, y + side * ny * 0.15

    def clearance(t):
        return min((distance_to_segment(point(t), a, b) for a, b in others), default=1)

    spots = (0.5, 0.38, 0.62, 0.28, 0.72)
    t = next((t for t in spots if clearance(t) > 0.12), max(spots, key=clearance))
    return point(t)


def draw(n, adj, source, undirected, out_path, circle=False, algo="bellman-ford"):
    pos = circle_layout(n) if circle else layered_layout(n, adj, source)
    edges = collect_edges(adj, undirected)
    tree, d = shortest_tree(n, adj, source, algo)
    blue, gray, dark = "#0072B2", "#8A8A8A", "#262626"

    bends = {}
    for u, v in edges:
        # hai canh nguoc chieu thi uon cong de khong de len nhau
        base = 0.18 if not undirected and (v, u) in edges else 0.0
        bends[u, v] = choose_bend(pos, u, v, base)

    drawn = [curve_point(pos[u], pos[v], bends[u, v], k / 20)
             for u, v in edges for k in range(21)] + pos
    xs, ys = [p[0] for p in drawn], [p[1] for p in drawn]
    left, right = min(xs) - 0.5, max(xs) + 0.5
    bottom, top = min(ys) - 0.95, max(ys) + 0.6  # chua cho cho d va chu thich
    scale = min(1.3, 16 / (right - left), 12 / (top - bottom))  # inch / don vi
    width = max(7, (right - left) * scale)
    fig = plt.figure(figsize=(width, (top - bottom) * scale), dpi=200)
    ax = fig.add_axes((0, 0, 1, 1))
    extra = (width / scale - (right - left)) / 2

    for (u, v), label in edges.items():
        on_tree = (u, v) in tree or (undirected and (v, u) in tree)
        ax.add_patch(FancyArrowPatch(
            pos[u], pos[v], connectionstyle=f"arc3,rad={bends[u, v]}",
            arrowstyle="-" if undirected else "-|>", mutation_scale=15,
            shrinkA=17, shrinkB=17, linewidth=2.6 if on_tree else 1.3,
            color=blue if on_tree else gray, zorder=2 if on_tree else 1))
        ax.text(*label_spot(pos, edges, u, v, bends[u, v]), label, ha="center",
                va="center", fontsize=11, fontweight="bold", zorder=3,
                color=blue if on_tree else dark)

    for i, (x, y) in enumerate(pos):
        ax.scatter(x, y, s=950, zorder=4, linewidths=1.6, edgecolors=dark,
                   color="#F4F4F4")
        ax.text(x, y, str(i), ha="center", va="center", fontsize=13,
                fontweight="bold", color="black", zorder=5)
        if d is not None:
            value = "∞" if d[i] == float("inf") else format_dist(d[i])
            ax.text(x, y + (0.34 if y > 0.01 else -0.34), f"d = {value}",
                    ha="center", va="center", fontsize=11, color=dark, zorder=5)

    note = f"{ALGOS[algo]}, nguồn s = {source}"
    if tree:
        note += "; cạnh đậm: cây đường đi ngắn nhất"
    if undirected and d is not None:
        note += " (tính theo đồ thị có hướng)"
    ax.text((left + right) / 2, bottom + 0.2, note, ha="center", va="center",
            fontsize=11, color=blue)

    ax.set_xlim(left - extra, right + extra)
    ax.set_ylim(bottom, top)
    ax.axis("off")
    fig.savefig(out_path)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description="Ve so do tu file do thi.")
    parser.add_argument("input", help="file do thi: dong dau 'n m', sau do moi dong 'u v w'")
    parser.add_argument("-o", "--output", default="dothi.png",
                        help="file anh .png, .svg hoac .pdf (mac dinh dothi.png)")
    parser.add_argument("--source", type=int, default=0,
                        help="dinh nguon de to duong di ngan nhat (mac dinh 0)")
    parser.add_argument("--algo", default="bellman-ford", choices=ALGOS,
                        help="thuat toan tim duong di (mac dinh bellman-ford)")
    parser.add_argument("--vo-huong", action="store_true",
                        help="ve khong co mui ten (mac dinh ve co huong)")
    parser.add_argument("--tron", action="store_true",
                        help="xep dinh tren duong tron thay vi xep lop")
    args = parser.parse_args()

    try:
        n, adj = read_graph(args.input)
        if not 0 <= args.source < n:
            raise ValueError(f"dinh nguon phai nam trong khoang 0..{n - 1}")
        if n > MAX_DOC_DUOC:
            print(f"Canh bao: do thi co {n} dinh, hinh se kho doc (nen <= {MAX_DOC_DUOC}).")
        draw(n, adj, args.source, args.vo_huong, args.output, args.tron, args.algo)
    except (OSError, ValueError) as e:
        sys.exit(f"Loi: {e}")
    print("Da luu:", args.output)


if __name__ == "__main__":
    main()
