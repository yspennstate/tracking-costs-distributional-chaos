"""Exhaust small counting functions and test the deficit construction exactly."""
from bisect import bisect_left
from itertools import accumulate, product
from math import isqrt


def gauges(n,g=(0,)):
    if len(g)==n+1:
        yield g
        return
    for b in range(g[-1],len(g)+1):
        yield from gauges(n,g+(b,))


def repair(g,d):
    v=[x//d for x in g]
    for i in range(len(g)-2,-1,-1):
        v[i]=max(v[i],v[i+1]-1)
    return tuple(v)


def lower_tests(horizon=7):
    schedules=[tuple(accumulate(bits,initial=0))
               for bits in product((0,1),repeat=horizon)]
    counts=0
    linear=0
    implications=0
    for g in gauges(horizon):
        counts+=1
        for d in (1,2,4,8):
            h=repair(g,d)
            assert h[0]==0 and all(y-x in (0,1) for x,y in zip(h,h[1:]))
            assert all(y>=x//d for x,y in zip(g,h))
            # Compare the reverse recurrence with the literal maximum and
            # all counting functions satisfying the lower bound.
            assert all(h[i]==max(g[t]//d-(t-i) for t in range(i,horizon+1))
                       for i in range(horizon+1))
            ok=[a for a in schedules if all(x>=y//d for x,y in zip(a,g))]
            assert tuple(map(min,zip(*ok)))==h
            linear+=1
            if d>1:
                bigger=repair(g,d//2)
                assert all(y>=2*x for x,y in zip(h,bigger))
                fixed={i for i in range(horizon) if h[i+1]>h[i]}
                for bits in product((0,1),repeat=horizon):
                    bad={i for i,x in enumerate(bits) if x}
                    S=fixed|bad
                    assert len(S&bad)==len(bad)
                    if 2*len(bad)<=len(S):
                        assert len(S)<=bigger[-1]
                        implications+=1
    return counts,linear,implications


def scales(b):
    vals=[1]
    while True:
        t=bisect_left(b,2*vals[-1])
        if t==len(b):
            break
        vals.append(t)
    return vals


def test(b):
    v=scales(b)
    if not v:
        raise AssertionError()
    for i,t in enumerate(v):
        stop=v[i+1] if i+1<len(v) else len(b)
        assert all(b[z]<2*t for z in range(t,stop))
        for j in range(i+1,len(v)):
            assert b[v[j]]>=(1<<(j-i))*t
    return v


def scale_examples():
    H=1<<16
    for name,func in (
            ("linear",lambda m:m),
            ("square root",isqrt),
            ("logarithm",lambda m:(m+1).bit_length()-1)):
        b=[func(m) for m in range(H+1)]
        v=test(b)
        print(name,*v)
    # A jump can force earlier samples even if the specified lower
    # count was previously zero.
    g=(0,0,0,0,0,0,0,0,8)
    print("jump",*g)
    print("repaired half",*repair(g,2))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    print("budgets, minima, implications",*lower_tests())
    scale_examples()
