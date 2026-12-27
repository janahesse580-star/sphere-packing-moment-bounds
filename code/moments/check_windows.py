"""Rational checks for the two-window appendix. Standard library, Python 3.10+."""
from fractions import Fraction as F
from math import factorial, prod
from itertools import permutations, combinations


def lower(x, d=12):
    assert x >= 0
    return sum(x**j / factorial(j) for j in range(d+1))


def upper(x, d=12):
    # Remaining positive terms are bounded by a geometric progression.
    assert 0 <= x < d+2
    return lower(x, d) + x**(d+1)/factorial(d+1)/(1-x/(d+2))


def bounds():
    q = F(12, 100000)
    mass = 1-q
    assert 1-1/lower(F(1, 100)) > F(9, 1000)
    assert F(1, 10**6)/F(9, 1000) < q
    assert 1 + 3*q/mass**2 < F(1001, 1000)
    # Constant factor and per-coordinate loss for all n>=100 and m>=1.
    assert upper(F(1, 100)+F(1, 600))/mass**2 < lower(F(13, 1000))
    assert F(1001, 2000)*upper(2*(F(34, 100)+F(1, 200))) < 1
    # Last step holds when alpha*n>=4.
    assert 1/lower(F(4)) + F(105, 100)/lower(F(247, 1000)) < 1
    # For the other case one may impose alpha*n>=14.
    assert lower(F(14), 36) > 1050000
    print("Rational exponential and conditional mass estimates passed")


def clocks(v):
    # Rates are deliberately nonuniform. Competing exponential clocks
    # give size-biased permutation probabilities by memorylessness.
    vertices = range(v)
    pairs = list(combinations(vertices, 2))
    rates = [F(i+1, i+3) for i in vertices]
    orders = [(p, prod(rates[i]/sum(rates[j] for j in p[k:])
                       for k, i in enumerate(p))) for p in permutations(vertices)]
    assert sum(a for p, a in orders) == 1
    for mask in range(1 << len(pairs)):
        adj = [{i} for i in vertices]
        for j, (x, y) in enumerate(pairs):
            if (mask >> j) & 1:
                adj[x].add(y)
                adj[y].add(x)
        wt = [sum(rates[j] for j in a) for a in adj]
        expected = [F(0)] * v
        second = F(0)
        for p, prob in orders:
            seen = set()
            kept = []
            for i in p:
                if not seen.intersection(adj[i]):
                    assert not set(kept).intersection(adj[i])
                    kept.append(i)
                    expected[i] += prob*wt[i]
                    second += prob*wt[i]**2
                seen.add(i)
        assert expected == rates
        assert second == sum(rates[i]*rates[j] for i in vertices for j in adj[i])
    return 1 << len(pairs), len(orders)*(1 << len(pairs))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    bounds()
    counts, orders = zip(*(clocks(v) for v in range(1, 6)))
    print("Labelled graphs", sum(counts), "weighted orders", sum(orders))
    print("All survival probability and second moment checks passed")
