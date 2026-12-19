"""Test optimal dictionaries and their upper bounds on directed graphs."""
from collections import Counter
from capacity import EXAMPLES, words, graph, maximum


def mult(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]


def power(A,m):
    R=eye(len(A))
    for _ in range(m):
        R=mult(R,A)
    return R


def add(A,B):
    return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]


def matrix(A):
    return tuple("".join(map(str,r)) for r in A)


def bouquet(m,q):
    n=m+q*m
    a=[[0]*n for _ in range(n)]
    i=1
    for d in [m]+[m+1]*q:
        path=[0]+list(range(i,i+d-1))+[0]
        for x,y in zip(path,path[1:]):
            assert not a[x][y]
            a[x][y]=1
        i+=d-1
    assert i==n
    C=[[0]*n for _ in range(n)]
    P=eye(n)
    for _ in range(m):
        P=mult(P,a)
        C=add(P,C)
    return a,C


def potential(w,r):
    n=0
    for a in reversed(w):
        if a==r:
            break
        n+=1
    return n


def check(A,C,r,length):
    assert all(x in (0,1) for row in C for x in row)
    assert mult(A,C)==mult(C,A) and min(C[r])==1
    a=matrix(A)
    W=words(a,length)
    subset=[]
    sr=0
    for w in W:
        price=1+potential(w[:-1],r)-potential(w[1:],r)
        assert price>=0
        sr+=price
        if C[w[-1]][w[0]]:
            subset.append(w)
        else:
            assert w[-1]!=r and r in w[:-1] and price==0
    assert Counter(w[:-1] for w in subset)==Counter(w[1:] for w in subset)
    assert sr==len(subset)==sum(
        row[i] for i,row in enumerate(mult(power(A,length-1),C)))
    small=int(len(W)<=225)
    if small:
        g,_=graph(a,length)
        assert maximum(g)==sr
    return sr,small,len(W)


def run():
    counts=Counter()
    def interval(a,c,r,lo,hi):
        results=[]
        for L in range(lo,hi+1):
            cap,tiny,n=check(a,c,r,L)
            counts["dictionaries"]+=1
            counts["words"]+=n
            counts["matching comparisons"]+=tiny
            results.append(cap)
        return results
    A=[[int(b) for b in row] for row in EXAMPLES["no-loop"]]
    B=power(A,2)
    C=power(A,3)
    assert matrix(B)==EXAMPLES["square"]
    print("first graph, lengths 3-17",*interval(A,C,1,3,17))
    print("second graph, lengths 2-11",*interval(B,C,1,2,11))
    for m in range(1,7):
        for q in range(1,5):
            a,c=bouquet(m,q)
            values=interval(a,c,0,m+1,m+8)
            if q==2:
                print("two long cycles, m",m,*values)
    print(dict(counts))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    run()
