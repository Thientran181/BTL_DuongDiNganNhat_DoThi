import argparse
import sys

from bellman_ford import bellman_ford
from dijkstra import dijkstra_heap
from floyd_warshall import floyd_warshall, get_path
from graph_io import path_from_trace, read_graph, write_matrix, write_single_source
from johnson import johnson

SINGLE_SOURCE = ("dijkstra", "bellman-ford")
NEG_CYCLE = "Do thi co chu trinh am, khong co duong di ngan nhat."


def solve(n, adj, algo, source, out_path):
    if source is not None and not 0 <= source < n:
        raise ValueError(f"dinh nguon phai nam trong khoang 0..{n - 1}")

    if algo in SINGLE_SOURCE:
        s = 0 if source is None else source
        if algo == "dijkstra":
            if any(w < 0 for edges in adj for _, w in edges):
                raise ValueError("Dijkstra khong dung duoc voi trong so am, "
                                 "hay chon bellman-ford")
            d, trace = dijkstra_heap(n, adj, s)
        else:
            d, trace, neg = bellman_ford(n, adj, s)
            if neg:
                raise ValueError(NEG_CYCLE)
        paths = [path_from_trace(trace, s, t) for t in range(n)]
        write_single_source(out_path, s, d, paths)
        return

    paths = None
    if algo == "floyd":
        D, nxt, neg = floyd_warshall(n, adj)
        if not neg and source is not None:
            paths = [p for t in range(n) if (p := get_path(nxt, source, t))]
    else:
        D, neg = johnson(n, adj)
    if neg:
        raise ValueError(NEG_CYCLE)
    write_matrix(out_path, D, paths)


def main():
    parser = argparse.ArgumentParser(description="Tim duong di ngan nhat tu file do thi.")
    parser.add_argument("input", help="file do thi: dong dau 'n m', sau do moi dong 'u v w'")
    parser.add_argument("--algo", default="dijkstra",
                        choices=[*SINGLE_SOURCE, "floyd", "johnson"])
    parser.add_argument("--source", type=int,
                        help="dinh nguon (mac dinh 0); voi floyd: in them duong di tu dinh nay")
    parser.add_argument("-o", "--output", default="ketqua.txt",
                        help="file ket qua, .txt hoac .csv (mac dinh ketqua.txt)")
    args = parser.parse_args()

    try:
        n, adj = read_graph(args.input)
        solve(n, adj, args.algo, args.source, args.output)
    except (OSError, ValueError) as e:
        sys.exit(f"Loi: {e}")
    print("Da luu:", args.output)


if __name__ == "__main__":
    main()
