import random


def random_graph(n, m, w_min=1, w_max=100, seed=None):

    if m > n * (n - 1):
        raise ValueError("m qua lon: toi da n * (n - 1) canh")
    rng = random.Random(seed)
    adj = [[] for _ in range(n)]
    for idx in rng.sample(range(n * (n - 1)), m):
        u = idx // (n - 1)
        v = idx % (n - 1)
        if v >= u:
            v += 1
        adj[u].append((v, rng.randint(w_min, w_max)))
    return adj


def density(n, m):
    return m / (n * (n - 1))




if __name__ == "__main__":
    n, m = 5, 8
    adj = random_graph(n, m, seed=1)
    edges = [(u, v) for u in range(n) for v, _ in adj[u]]

    print("So canh        =", len(edges))
    print("Mat do rho     =", density(n, m))
    print("Khong khuyen   =", all(u != v for u, v in edges))
    print("Khong song song =", len(edges) == len(set(edges)))

    print("Tai lap duoc   =", adj == random_graph(n, m, seed=1))