"""Exact trace formulas for circuits sharing one vertex. Python 3.10+."""
from math import comb
from capacity import graph, maximum, words
from reset import check, matrix, eye, add, mult, potential


def circuits(lengths):
    size = 1 + sum(d - 1 for d in lengths)
    a = [[0]*size for _ in range(size)]
    i = 1
    for d in lengths:
        path = [0] + list(range(i, i+d-1)) + [0]
        for x, y in zip(path, path[1:]):
            assert not a[x][y]
            a[x][y] = 1
        i += d - 1
    assert i == size
    return a


def selector(a, m, n):
    result = [[0]*len(a) for _ in a]
    p = eye(len(a))
    for i in range(n):
        if i >= n-m:
            result = add(p, result)
        p = mult(p, a)
    return result


def traces(m, n, q, end):
    values = [0] * (end + 1)
    for t in range(1, end + 1):
        if t == m:
            values[t] += m
        if t == n:
            values[t] += n*q
        if t > m:
            values[t] += values[t-m]
        if t > n:
            values[t] += q*values[t-n]
    return values


def rooted(m, n, q, t):
    # Count a walk of length t with a marked visit to the hub.
    total = 0
    for b in range(t//n + 1):
        a, rem = divmod(t - b*n, m)
        if rem:
            continue
        k = a+b
        ways = t * comb(k, b) * q**b
        term, remainder = divmod(ways, k)
        assert remainder == 0
        total += term
    return total


def small():
    dictionaries = word_count = assignments = singles = 0
    extra = periodic = 0
    for n in range(2, 9):
        for m in range(1, n+1):
            for q in range(1, 4):
                a = circuits([m]+[n]*q)
                c = selector(a, m, n)
                g, _ = graph(matrix(a), 1)
                assert maximum(g) == n
                singles += 1
                p = traces(m, n, q, 2*n+2)
                for length in range(2, n+2):
                    value, matched, count = check(a, c, 0, length)
                    assert value == sum(p[length-1+n-m:length-1+n])
                    if not matched and count <= 420:
                        g, _ = graph(matrix(a), length)
                        assert maximum(g) == value
                        matched = 1
                    dictionaries += 1
                    word_count += count
                    extra += int(length <= m)
                    periodic += int(m == n)
                    assignments += matched
    print("length ones, dictionaries, short, equal, words, assignments",
          singles, dictionaries, extra, periodic, word_count, assignments)


def large():
    verified = 0
    for n in range(2, 15):
        for m in range(1, n+1):
            for q in (1, 2, 3, 8, 11):
                p = traces(m, n, q, 192)
                for t in range(1, 193):
                    assert p[t] == rooted(m, n, q, t)
                    verified += 1
    print("rooted trace comparisons", verified)
    for m, n, q in [(2, 3, 2), (3, 7, 2), (1, 5, 3)]:
        p = traces(m, n, q, 12+n)
        print(m, n, q, "lengths 2 through 12",
              *(sum(p[i-1+n-m:i-1+n]) for i in range(2, 13)))


def multiple_short():
    a = matrix(circuits([2, 2, 3]))
    g, _ = graph(a, 4)
    value = maximum(g)
    upper = sum(1 + potential(w[:-1], 0) - potential(w[1:], 0)
                for w in words(a, 4))
    assert (value, upper) == (13, 15)
    print("two short petals, capacity and upper bound", value, upper)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    small()
    large()
    multiple_short()
