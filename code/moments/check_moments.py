"""Integer tests of the anchored and full subset identities.
Python 3.10 or later, standard library. Run with assertions enabled.
The discrete test weights stress the identities and need not satisfy
the analytic small-perturbation hypothesis in the paper.
"""
from functools import cache
from itertools import combinations, product, permutations
from math import prod, factorial, comb
from fractions import Fraction
import sys

assert __debug__
@cache
def sub(a):
    return tuple(b for j in range(len(a)+1) for b in combinations(a,j))

def rem(a,b):
    return tuple(x for x in a if x not in b)

@cache
def union(a,b):
    return tuple(sorted(set(a).union(b)))

def finite(v, forbidden, t):
    # F is 0 on forbidden pairs and the diagonal, 1 or 2 elsewhere.
    # m_A = 2**(-ex[A]) for legal A. ex does not store floating values.
    V=tuple(range(v))
    ff=set(forbidden)
    def f(a,b):
        i,j=sorted((a,b))
        return 0 if i==j or (i,j) in ff else 1+int((i+3*j)%4!=0)
    def h(a,b):return f(a,b)-1
    def c(a,b):return h(a,b)+((1 << (v+a)) if a==b else 0)
    ex={a:sum(v+i for i in a)-sum(h(i,j) for i,j in combinations(a,2))
        for a in sub(V) if all(f(i,j) for i,j in combinations(a,2))}
    # Check every anchor entry with a common denominator q**2.
    q=1 << (2*v-1)
    for a in ex:
        p=[(q >> (v+i))*prod(f(i,j) for j in a) for i in V]
        for i,j in product(V,repeat=2):
            b=union(a,(i,j))
            lhs=0 if b not in ex else (1 << (4*v-2+ex[a]-ex[b]))
            rhs=(q*int(i in a)+p[i])*(q*int(j in a)+p[j])
            rhs+=q*p[i]*int(i==j)+p[i]*p[j]*h(i,j)
            assert lhs==rhs
    # Independent construction of the matrix by two subset differences.
    @cache
    def left(a,b):
        return sum((-1)**(len(a)-len(x))*(1 << (ex[x]+ex[b]-ex[union(x,b)]))
                   for x in sub(a) if union(x,b) in ex)
    def original(a,b):
        return sum((-1)**(len(b)-len(y))*left(a,y) for y in sub(b))

    # Choose the union U of Z-edge endpoints in a pin matching.
    # Sum weights on graphs with no isolated vertices by vertex deletion.
    @cache
    def z_graph(u):
        return sum((-1)**(len(u)-len(x))*(1 << (sum(v+i for i in u)
                     -sum(h(i,j) for i,j in combinations(x,2)))) for x in sub(u))
    @cache
    def pin(p):
        ident=tuple(i for i,j in p if i==j)
        return sum(z_graph(u)*prod(c(i,j) for i,j in p if i not in u) for u in sub(ident))

    # Assemble the residual kernel by choosing the neighbourhood of each
    # left vertex. No empty row or column and no isolated single edge.
    @cache
    def residual(a,b):
        if not a or not b:return int(not a and not b)
        rows=[[(y,prod(h(i,j) for j in y)) for y in sub(b)
               if y and all(h(i,j) for j in y)] for i in a]
        total=0
        for rr in product(*rows):
            deg={j:sum(j in y for y,w in rr) for j in b}
            if min(deg.values())==0:continue
            if any(len(y)==1 and deg[y[0]]==1 for y,w in rr):continue
            total+=prod(w for y,w in rr)
        return total

    # Reconstruct by partitioning the matching endpoints, both sides.
    count=0
    pats=[a for a in ex if len(a)<=t]
    for ai,a in enumerate(pats):
        for b in pats[:ai+1]:
            z=0
            for x in sub(a):
                for y in sub(b):
                    if len(x)!=len(y):continue
                    d=residual(rem(a,x),rem(b,y))
                    if d:z+=d*sum(pin(tuple(zip(x,yy))) for yy in permutations(y))
            assert z==original(a,b),(ff,a,b,z,original(a,b))
            count+=1
    return len(ex)*v*v,count

def graph_check(r,s):
    # Subset (zeta) transform. For EVERY subgraph of K_{r,s},
    # check the direct residual sum against inclusion and exclusion.
    v=r+s
    edges=tuple(product(range(r),range(r,v)))
    bits=tuple(1 << i for i in range(len(edges)))
    incident=[sum(b for e,b in zip(edges,bits) if i in e) for i in range(v)]
    total=1 << len(edges)
    for signs in (1,-1):
        weights=[1 if signs==1 or i%3 else -1 for i in range(len(edges))]
        sums=[0]*total
        ie=[0]*total
        for m in range(total):
            degree=[(m&d).bit_count() for d in incident]
            one=[e for e,b in zip(edges,bits) if b&m and all(degree[i]==1 for i in e)]
            isolated=degree.count(0)
            ok=not one and not isolated
            if ok:
                witness=0
                for d in incident:
                    z=m&d
                    for _ in range(min(z.bit_count(),2)):
                        witness|=z&-z
                        z&=z-1
                deg=[(witness&d).bit_count() for d in incident]
                assert min(deg)>0
                assert sum(x+1 for x in deg if x>=2)>=v
                assert all(deg[i]+deg[j]>2 for (i,j),b in zip(edges,bits) if b&witness)
            w=prod(a for a,b in zip(weights,bits) if b&m)
            sums[m]=int(ok)*w
            ie[m]=sum((-1)**i*comb(isolated+len(one),i)
                      for i in range(1+isolated+len(one)))*w
        for b in bits:
            for m in range(total):
                if m&b:
                    sums[m]+=sums[m^b]
                    ie[m]+=ie[m^b]
        assert sums==ie
    return 2*total

def constants():
    def low(x):
        return sum(x**j/factorial(j) for j in range(8))
    assert low(Fraction(288,1000))>Fraction(4,3)
    assert low(Fraction(694,1000))>2
    assert 2*Fraction(22,7)*Fraction(6,5)*Fraction(3,2)<36
    assert 200<3**5 and 24*2*Fraction(1,3)**73<Fraction(1,2)
    assert Fraction(1,49)<Fraction(3,100)
    assert 5-40+14==-21 and Fraction(97,100)-Fraction(1,3)**52>Fraction(96,100)
    for p in range(36):
        for q in range(36):
            for j in range(min(p,q)+1):
                count=comb(p,j)*comb(q,j)*factorial(j)
                assert count**2<=factorial(p)*factorial(q)*(max(p,q)+1)**(p+q-2*j)
    print("Scalar and matching count checks passed")

if __name__=='__main__':
    if sys.flags.optimize:raise RuntimeError("Use an interpreter without -O")
    constants()
    a=m=g=0
    for v in range(1,6):
        for forbidden in sub(tuple(combinations(range(v),2))):
            aa,mm=finite(v,forbidden,min(v,4))
            a+=aa
            m+=mm
            g+=1
    print("Labelled forbidden graphs",g,"anchor entries",a,"moment entries",m)
    print("Weighted bipartite subgraphs",sum(graph_check(*s) for s in ((1,4),(2,3),(3,3),(3,4),(4,4))))
    print("All exact checks passed")
