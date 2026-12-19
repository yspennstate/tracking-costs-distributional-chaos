"""Test short windows on arbitrary lists by building the cyclic walks."""
from collections import Counter
from itertools import combinations_with_replacement
from capacity import graph, maximum
from reset import matrix
from circuits import circuits


def optimum(ds, u):
    assert 0 <= u < 2*min(ds)
    short = [i for i, d in enumerate(ds) if d <= u]
    long = [i for i, d in enumerate(ds) if d > u]
    paths = [(i, j) for i, j in combinations_with_replacement(short, 2)
             if i != j]
    paths.extend((i,) for i in short)
    if short:
        k = max(short, key=ds.__getitem__)
        paths.extend((k, j) for j in long)
        extra = len(long)*ds[k]
    else:
        paths.extend((j,) for j in long)
        extra = 0
    answer = len(short)*sum(ds[i] for i in short)
    answer += sum(ds[i] for i in long) + extra
    return answer, paths


def verify(ds, u, graph_matrix):
    answer, walks = optimum(ds, u)
    blocks = []
    i = 1
    for d in ds:
        blocks.append((0, *range(i, i+d-1)))
        i += d-1
    used = set()
    for route in walks:
        cycle = tuple(v for j in route for v in blocks[j])
        n = len(cycle)
        for position in range(n):
            w = tuple(cycle[(position+k) % n] for k in range(u+2))
            assert w not in used
            assert all(graph_matrix[x][y] == "1" for x, y in zip(w, w[1:]))
            used.add(w)
    assert len(used) == answer
    g, _ = graph(graph_matrix, u+2)
    matched = int(len(g) <= 94)
    if matched:
        assert maximum(g) == answer
    return matched, len(used)


def run():
    counts = Counter()
    for size in range(2, 5):
        for ds in combinations_with_replacement(range(1, 8), size):
            if ds[1] == 1:
                continue
            a = matrix(circuits(ds))
            counts["lists"] += 1
            for u in range(2*min(ds)):
                matched, words = verify(ds, u, a)
                counts["assignments"] += matched
                counts["walk checks"] += 1
                counts["windows"] += words
                if len({d for d in ds if d <= u}) >= 2 and max(ds) > u:
                    counts["mixed lengths"] += 1
    print(dict(counts))
    assert optimum([2, 2, 3], 2)[0] == 13


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    run()
