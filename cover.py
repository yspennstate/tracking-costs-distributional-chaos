"""Finite checks for covers, delays and the minimum of two budgets.

All computations use integers or exact rational arithmetic. No finite
test proves a statement about the convergence of an infinite series.
"""
from bisect import bisect_left
from fractions import Fraction as F
from itertools import product
from random import Random


def depth(ell,e):
    d=0
    while ell>e*(1<<d):
        d+=1
    return d


def cover(ell,prices,starts):
    # A base-2^ell digit consists of one digit of each randomizer.
    assert all(a>=b for a,b in zip(prices,prices[1:]))
    assert all(a<b for a,b in zip(starts,starts[1:]))
    choices=[]
    covered=F(0)
    discarded=F(0)
    for e,A in zip(prices,starts):
        d=depth(ell,e)
        assert e/2< F(ell,2**d) <= e
        length=F(1,2**(ell*d))
        if d>A:
            discarded+=length
            continue
        left=covered/length
        assert left.denominator==1
        index=int(left)
        box=[0]*ell
        for t in reversed(range(d)):
            for c in range(ell):
                box[c]|=((index>>(t*ell+c))&1)<<t
        choices.append((A,d,tuple(box)))
        covered+=length
        assert covered<=1
        if covered==1:
            break
    assert discarded<=sum(F(1,2**(ell*(a+1))) for a in starts)
    return choices,covered


def exact_test():
    total=0
    for ell in (1,2,3,4):
        # Test a depth change and deliberately discard an early box.
        prices=[F(1)]*(1+2**ell)+[F(2,3)]*4096
        boxes,covered=cover(ell,prices,range(len(prices)))
        assert covered==1
        D=max(d for A,d,b in boxes)
        active={}
        for A,d,box in boxes:
            assert d<=A
            assert len(box)==ell
            # Allow different parts to ask for overlapping prefixes.
            mask=set(box)
            assert F(len(mask),1<<d)<=prices[A]
            key=(d,box)
            assert key not in active
            active[key]=A
        for z in product(range(2**D),repeat=ell):
            n=0
            for d in range(D+1):
                key=(d,tuple(x>>(D-d) for x in z))
                n+=int(key in active)
            assert n==1
            total+=1
        print("dimension, boxes, finest depth",ell,len(boxes),D)
    return total


def checks():
    # Maximal budgets outside the interval are continued by the identity.
    rng=Random(263)
    count=0
    for h in (40,96,224):
        for _ in range(64):
            def make():
                f=[0]
                for i in range(1,h+1):
                    f.append(max(f[-1],rng.randrange(i+1)))
                return f
            b,g=make(),make()
            def value(f,i):
                return i if i>h else f[i]
            def inverse(f,m):
                a=bisect_left(f,m)
                return a if a<=h else max(m,h+1)
            def ladder(f,t):
                return inverse(f,2*t)
            small=list(map(min,b,g))
            high=[min(x,value(g,2*i)) for i,x in enumerate(b)]
            for t in range(1,h+2):
                check=ladder(high,ladder(high,t))
                assert check>=ladder(small,t)
                assert max(ladder(b,t),ladder(g,t))==ladder(small,t)
                for r in range(4):
                    # Least n with b(floor(g(n)/2^r))>=2t.
                    p=inverse(g,(1<<r)*inverse(b,2*t))
                    u=t
                    for j in range(2+r):
                        u=ladder(small,u)
                    assert ladder(small,t)<=p<=u
                    assert value(b,value(g,p)>>r)>=2*t
                    assert value(b,value(g,p-1)>>r)<2*t
                    count+=1
    return count


def alternation():
    # Complementary counts. Use an event list so very long
    # intervals need no array indexed by calendar time.
    ends=[2**(2**j) for j in range(12)]
    tab=[(1,1)]
    for j,(a,b) in enumerate(zip(ends,ends[1:])):
        v=list(tab[-1])
        v[j%2]+=b-a
        tab.append(tuple(v))
    def entry(i,t):
        m=2*t
        for j,(x,y) in enumerate(zip(tab,tab[1:])):
            if x[i]<m<=y[i]:
                return ends[j]+m-x[i]
        return None
    def hist(i):
        t=1
        result=[0]*(len(ends)-1)
        while t:
            if 2<=t<ends[-1]:
                j=bisect_left(ends,t+1)-1
                result[j]+=1
            u=[entry(k,t) for k in range(2)]
            t=u[i] if i<2 else (max(u) if all(u) else None)
        return result
    A,B,H=map(hist,range(3))
    assert max(H)==1
    for j in range(4,len(H)):
        assert (A if j%2==0 else B)[j]>=2**(j-2)
    print("epoch, first, second, minimum")
    for row in zip(range(len(H)),A,B,H):
        print(*row)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    print("unique memberships",exact_test())
    print("inverse comparisons",checks())
    alternation()
