import csv
import math

INF = float("inf")


def _parse_weight(text):
    try:
        return int(text)
    except ValueError:
        w = float(text)
        if not math.isfinite(w):
            raise ValueError("trong so phai huu han")
        return w


def read_graph(path):
    """Doc do thi co huong dang danh sach canh, tra ve (n, adj)."""
    n = m = None
    adj = []
    count = 0

    with open(path, encoding="utf-8-sig") as f:
        for line_no, line in enumerate(f, 1):
            parts = line.split("#")[0].split()
            if not parts:
                continue
            try:
                if n is None:
                    if len(parts) != 2:
                        raise ValueError("dong dau phai la: n m")
                    n, m = int(parts[0]), int(parts[1])
                    if n <= 0 or m < 0:
                        raise ValueError("can n > 0 va m >= 0")
                    adj = [[] for _ in range(n)]
                    continue

                if len(parts) != 3:
                    raise ValueError("moi canh phai la: u v w")
                u, v = int(parts[0]), int(parts[1])
                if not (0 <= u < n and 0 <= v < n):
                    raise ValueError(f"dinh phai nam trong khoang 0..{n - 1}")
                adj[u].append((v, _parse_weight(parts[2])))
                count += 1
            except ValueError as e:
                raise ValueError(f"{path}, dong {line_no}: {e}") from None

    if n is None:
        raise ValueError(f"{path}: file rong")
    if count != m:
        raise ValueError(f"{path}: khai bao {m} canh nhung doc duoc {count}")
    return n, adj


def format_dist(x):
    if x == INF:
        return "INF"
    if isinstance(x, float):
        return f"{x:.12g}"
    return str(x)


def path_from_trace(trace, s, t):
    path = [t]
    while t != s:
        t = trace[t]
        if t == -1:
            return []
        path.append(t)
    return path[::-1]


def _format_path(path):
    return " -> ".join(map(str, path))


def write_single_source(out_path, s, d, paths):
    """Ghi ket qua tu mot dinh nguon; duoi .csv thi ghi bang, con lai ghi bao cao."""
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        if out_path.lower().endswith(".csv"):
            writer = csv.writer(f)
            writer.writerow(["dinh", "khoang_cach", "duong_di"])
            for t, dist in enumerate(d):
                writer.writerow([t, format_dist(dist), _format_path(paths[t])])
        else:
            f.write(f"Dinh nguon: {s}\n")
            for t, dist in enumerate(d):
                detail = f"  ({_format_path(paths[t])})" if paths[t] else ""
                f.write(f"{s} -> {t}: {format_dist(dist)}{detail}\n")


def write_matrix(out_path, D, paths=None):
    """Ghi ma tran khoang cach; paths (neu co) chi duoc ghi vao bao cao .txt."""
    n = len(D)
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        if out_path.lower().endswith(".csv"):
            writer = csv.writer(f)
            writer.writerow([""] + list(range(n)))
            for i, row in enumerate(D):
                writer.writerow([i] + [format_dist(x) for x in row])
        else:
            f.write("Ma tran khoang cach (hang: dinh di, cot: dinh den)\n")
            for row in D:
                f.write(" ".join(format_dist(x) for x in row) + "\n")
            if paths:
                f.write("\nDuong di:\n")
                for path in paths:
                    f.write(_format_path(path) + "\n")
