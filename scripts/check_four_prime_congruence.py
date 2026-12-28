#!/usr/bin/env python3
"""Exact congruence obstruction for four-prime ideal-intersection Laplacians.

No third-party package and no numerical eigenvalue computation.
"""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import factorial, prod
import json

SUPPORTS = tuple(range(1, 15))

def quotient(exponents):
    assert len(exponents) == 4
    w = [prod(exponents[i] for i in range(4) if s & (1 << i)) for s in SUPPORTS]
    return [[sum(w[k] for k, u in enumerate(SUPPORTS) if not s & u)
             if i == j else -w[j] if not s & t else 0
             for j, t in enumerate(SUPPORTS)] for i, s in enumerate(SUPPORTS)]

def characteristic(Q):
    """Monic characteristic coefficients, descending, over Z."""
    n = len(Q)
    B = [[int(i == j) for j in range(n)] for i in range(n)]
    sparse = [[(k, v) for k, v in enumerate(row) if v] for row in Q]
    out = [1]
    for k in range(1, n + 1):
        C = [[sum(v * B[m][j] for m, v in row) for j in range(n)]
             for row in sparse]
        trace = sum(C[i][i] for i in range(n))
        assert trace % k == 0
        c = -trace // k
        out.append(c)
        for i in range(n):
            C[i][i] += c
        B = C
    assert not any(any(row) for row in B), "Cayley-Hamilton residual"
    return out

def synthetic(cs, r, p):
    q = [cs[0]]
    for c in cs[1:-1]:
        q.append((c + r * q[-1]) % p)
    return q, (cs[-1] + r * q[-1]) % p

def factor_linear(cs, p):
    c, mult = [x % p for x in cs], []
    for r in range(p):
        k = 0
        while len(c) > 1:
            q, rem = synthetic(c, r, p)
            if rem:
                break
            c, k = q, k + 1
        mult.append(k)
    assert c[0] == 1
    return mult, c

def bareiss(A):
    a = [list(row) for row in A]
    n, sign, prev = len(a), 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            r = next((r for r in range(k+1, n) if a[r][k]), None)
            if r is None:
                return 0
            a[k], a[r] = a[r], a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                val = pivot * a[i][j] - a[i][k] * a[k][j]
                assert val % prev == 0
                a[i][j] = val // prev
            a[i][k] = 0
        prev = pivot
    return sign * a[-1][-1]

def evaluate(c, x):
    acc = 0
    for v in c:
        acc = x * acc + v
    return acc

def literal_quotient(exponents):
    vertices = [v for v in product(*(range(a+1) for a in exponents))
                if v not in ((0,)*4, tuple(exponents))]
    labels = {v: sum(1 << i for i, (x, a) in enumerate(zip(v, exponents)) if x < a)
              for v in vertices}
    counts = Counter(labels.values())
    nonisolated = [v for v in vertices if labels[v] != 15]
    Q = []
    for s in SUPPORTS:
        row = None
        for v in (u for u in nonisolated if labels[u] == s):
            r = [0] * 14
            for w in nonisolated:
                if v == w:
                    continue
                # Nonadjacent in the ideal-intersection graph iff no coordinate
                # of the intersection falls strictly below the terminal bound.
                if all(max(a, b) == bound for a, b, bound in zip(v, w, exponents)):
                    r[labels[w]-1] -= 1
                    r[s-1] += 1
            if row is None:
                row = r
            else:
                assert r == row
        Q.append(row)
    return Q, len(vertices), len(nonisolated), counts[15]

def ordered_multiplicity(a):
    return factorial(4) // prod(factorial(v) for v in Counter(a).values())

EXPECTED = {2: (2, 5), 3: (3, 22), 5: (50, 471), 7: (170, 2081), 11: (916, 13788), 13: (1697, 27346)}
RESIDUAL3 = {
    (0,1,2,2): ([2,1,6], [1,1,0,2,2,1]),
    (1,1,2,2): ([3,1,2], [1,2,1,2,1,2,0,0,1]),
    (1,2,2,2): ([2,0,0], [1,0,0,2,0,0,2,0,0,1,0,0,1]),
}

def main():
    a = (2,3,4,5)
    Q = quotient(a)
    direct, n, n0, isolated = literal_quotient(a)
    assert direct == Q and (n,n0,isolated) == (358,239,119)
    c = characteristic(Q)
    for x in range(-7, 8):
        assert evaluate(c,x) == bareiss([[int(i == j)*x - Q[i][j]
                                        for j in range(14)] for i in range(14)])
    mult, res = factor_linear(c,3)
    assert (mult,res) == RESIDUAL3[(0,1,2,2)]
    assert [evaluate(res,x)%3 for x in range(3)] == [1,1,1]
    result = {}
    for p, (unord, ordered) in EXPECTED.items():
        bad, count = [], 0
        for a in combinations_with_replacement(range(p),4):
            m, r = factor_linear(characteristic(quotient(a)),p)
            if len(r)>1:
                bad.append(a)
                count += ordered_multiplicity(a)
                if p==3:
                    assert (m,r)==RESIDUAL3[a]
        assert (len(bad),count)==(unord,ordered)
        result[p] = {"unordered_excluded":len(bad),"ordered_excluded":count,"ordered_total":p**4}
    total = 30030**4
    survivors = prod(p**4-EXPECTED[p][1] for p in EXPECTED)
    assert (total,survivors,total-survivors)==(813244863240810000,33146731094400,813211716509715600)
    print(json.dumps({"named_instance":{"vertices":n,"nonisolated":n0,"isolated":isolated,
                                      "determinant_comparisons":15,
                                      "mod3_multiplicities":mult,"residual":res},
                      "residue_tests":result,"mod30030":{"excluded":total-survivors,
                      "survivors_not_excluded":survivors,"total":total}},sort_keys=True))
    print("PASS")

if __name__=="__main__":
    main()
