import random
import sys

def random_graph(n, m, w_min=1, w_max=100, seed=None):

    if m > n * (n - 1):
        raise ValueError("m qua lon: toi da n * (n - 1) canh")
    rng = random.Random(seed)
    adj = [[] for _ in range(n)]
    # Chon m cap (u, v) khac nhau, u != v, tu n * (n - 1) cap co the
    for idx in rng.sample(range(n * (n - 1)), m):
        u = idx // (n - 1)
        v = idx % (n - 1)
        if v >= u:
            v += 1
        adj[u].append((v, rng.randint(w_min, w_max)))
    return adj


def density(n, m):
    return m / (n * (n - 1))

def demo():
    n, m = 5, 8
    adj = random_graph(n, m, seed=1)
    edges = [(u, v) for u in range(n) for v, _ in adj[u]]

    print("So canh        =", len(edges))
    print("Mat do rho     =", density(n, m))
    print("Khong khuyen   =", all(u != v for u, v in edges))
    print("Khong song song =", len(edges) == len(set(edges)))

    print("Tai lap duoc   =", adj == random_graph(n, m, seed=1))


def write_graph(path, adj):
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"{len(adj)} {sum(map(len, adj))}\n")
        for u, edges in enumerate(adj):
            for v, w in edges:
                f.write(f"{u} {v} {w}\n")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        demo()
    elif len(args) != 3:
        sys.exit("Cach dung: python src/graph_gen.py <so_dinh> <so_canh> <file>")
    else:
        try:
            n, m = int(args[0]), int(args[1])
            if n < 2 or m < 0:
                raise ValueError("can so_dinh >= 2 va so_canh >= 0")
            write_graph(args[2], random_graph(n, m, seed=1))
        except (OSError, ValueError) as e:
            sys.exit(f"Loi: {e}")
        print("Da luu:", args[2])