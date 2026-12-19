"""Exact separation capacities. Python 3.10+, no third-party modules."""
from itertools import combinations, product
from collections import Counter


EXAMPLES = {
    "binary": ("11","11"),
    "golden": ("11","10"),
    "no-loop": ("010","101","100"),
    "regular": ("011","101","110"),
    "square": ("101","110","010"),
}


def adjacency(matrix):
    return [[j for j, a in enumerate(row) if a=="1"] for row in matrix]


def words(matrix,length):
    adj=adjacency(matrix)
    paths=[(i,) for i in range(len(matrix))]
    for _ in range(length-1):
        paths=[w+(a,) for w in paths for a in adj[w[-1]]]
    return paths


def graph(matrix,length):
    paths=words(matrix,length)
    labels={w:i for i,w in enumerate(paths)}
    adj=adjacency(matrix)
    g=[{labels[w[1:]+(b,)] for b in adj[w[-1]]} for w in paths]
    trace=sum(matrix[w[-1]][w[0]]=="1" for w in paths)
    return g,trace


def maximum(g):
    """Minimum-cost assignment with zero cost on real transitions.

    A dummy match i -> i costs one, a prohibited edge costs n+1.
    The dual inequalities and equal objectives certify optimality.
    """
    n=len(g)
    cost=[[0 if j in g[i] else 1 if j==i else n+1 for j in range(n)]
          for i in range(n)]
    u=[0]*(n+1)
    v=[0]*(n+1)
    match=[0]*(n+1)
    arc=[0]*(n+1)
    inf=10*(n+1)**2
    for i in range(1,n+1):
        match[0]=i
        least=[inf]*(n+1)
        seen=[False]*(n+1)
        j=0
        while match[j]:
            seen[j]=True
            a=match[j]
            delta=inf
            nxt=0
            row=cost[a-1]
            for b in range(1,n+1):
                if seen[b]:
                    continue
                val=row[b-1]-u[a]-v[b]
                if val<least[b]:
                    arc[b]=j
                    least[b]=val
                if least[b]<delta:
                    delta=least[b]
                    nxt=b
            assert 0< nxt <= n and 0<=delta<inf
            for b in range(n+1):
                if seen[b]:
                    u[match[b]]+=delta
                    v[b]-=delta
                else:
                    least[b]-=delta
            j=nxt
        while j:
            prev=arc[j]
            match[j]=match[prev]
            j=prev
    assignment=[None]*n
    for j in range(1,n+1):
        assignment[match[j]-1]=j-1
    assert sorted(assignment)==list(range(n))
    assert all(j in g[i] or i==j for i,j in enumerate(assignment))
    value=sum(cost[i][j] for i,j in enumerate(assignment))
    assert value==sum(u[1:])+sum(v[1:])
    assert all(u[i+1]+v[j+1]<=cost[i][j] for i in range(n) for j in range(n))
    covered={i for i,j in enumerate(assignment) if j in g[i]}
    assert {assignment[i] for i in covered}==covered
    assert len(covered)==n-value
    return len(covered)


def direct(g,k):
    """Test for indefinitely many simultaneous moves of k distinct tokens."""
    layers={}
    for group in combinations(range(len(g)),k):
        moves=set()
        for ends in product(*(g[i] for i in group)):
            if len(set(ends))==k:
                moves.add(tuple(sorted(ends)))
        layers[group]=moves
    active=set(layers)
    while active:
        keep={state for state in active if active & layers[state]}
        if keep==active:
            return True
        active=keep
    return False


def primitive(a):
    adj=adjacency(a)
    if max(map(len,adj))<2:
        return False
    r=[{i} for i in range(len(adj))]
    for _ in range(1+len(a)**2):
        r=[{s for u in reach for s in adj[u]} for reach in r]
        if all(len(q)==len(a) for q in r):
            return True
    return False


def tiny():
    counts=Counter()
    for n in (2,3):
        for parts in product("01",repeat=n*n):
            a=tuple("".join(parts[k:k+n]) for k in range(0,n*n,n))
            if not primitive(a):
                continue
            counts["matrices"]+=1
            for length in (1,2,3):
                g,trace=graph(a,length)
                value=maximum(g)
                assert trace<=value<=len(g)
                counts["assignments"]+=1
                if len(g)<=6:
                    for k in range(1,len(g)+1):
                        assert direct(g,k)==(k<=value)
                        counts["token tests"]+=1
    return counts


def table():
    for name,matrix in EXAMPLES.items():
        assert primitive(matrix)
        rows=[]
        for length in range(1,19):
            g,trace=graph(matrix,length)
            if len(g)>290:
                break
            n=maximum(g)
            assert trace<=n<=len(g)
            if name=="golden" and length>1:
                assert n==trace
            if name in ("binary","regular"):
                assert n==len(g)
            rows.append((length,trace,n,len(g)))
        print(name,*rows)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    print(dict(tiny()))
    print("length, closed words, maximum separated, legal words")
    table()
