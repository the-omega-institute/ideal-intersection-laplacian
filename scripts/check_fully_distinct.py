"""
Diagnostic for the fully-distinct exponent vector (k1, k2, k3).

For n = p1^k1 p2^k2 p3^k3 with k1, k2, k3 pairwise distinct, remove
universal vertices as in check_open_region.py. The equitable partition
has 6 cells indexed by the nonempty proper subsets of {1, 2, 3}. The
Laplacian quotient B has characteristic polynomial x * g(x) with g of
degree 5.

This script:
  1. Builds B for given (k1, k2, k3).
  2. Computes g(x) = det(xI - B) / x.
  3. Factors g over Z.
  4. For a range of triples, reports whether g has a noninteger root.

Diagnostic, not proof. Requires sympy.
"""

import sys

try:
    from sympy import symbols, Matrix, Poly, factor_list, nroots
except ImportError:
    print("ERROR: sympy is required. pip install sympy")
    sys.exit(1)


x = symbols('x')


def quotient_matrix(k1, k2, k3):
    """Return the 6x6 quotient matrix B for (k1, k2, k3)."""
    # Cell sizes for supports
    m = {
        (1,): k1, (2,): k2, (3,): k3,
        (1, 2): k1 * k2, (1, 3): k1 * k3, (2, 3): k2 * k3
    }

    # Cells in order
    cells = [(1,), (2,), (3,), (1, 2), (1, 3), (2, 3)]

    n = len(cells)
    N = [[0] * n for _ in range(n)]  # neighbor counts

    for i, S in enumerate(cells):
        for j, T in enumerate(cells):
            if i == j:
                N[i][j] = m[S] - 1  # internal
            elif set(S) & set(T):
                N[i][j] = m[T]  # complete join
            # else 0

    # Degrees
    d = [sum(row) for row in N]

    # Internal neighbors contribute to both the degree and N's diagonal.
    # Their contributions cancel on vectors that are constant in each cell.
    return Matrix.diag(*d) - Matrix(N)


def analyze(k1, k2, k3):
    B = quotient_matrix(k1, k2, k3)
    g_poly = B.charpoly(x).as_poly().exquo(Poly(x, x))
    _, factors = factor_list(g_poly, x)
    degrees = [factor.degree() for factor, _ in factors]
    has_irr = any(degree >= 2 for degree in degrees)
    # Numerical roots
    roots = nroots(g_poly, n=20)
    real_nonint = []
    for r in roots:
        rc = complex(r)
        if abs(rc.imag) < 1e-12:
            val = rc.real
            if abs(val - round(val)) > 1e-10:
                real_nonint.append(val)
    return {
        'k': (k1, k2, k3),
        'g': g_poly,
        'factor_degrees': degrees,
        'has_irreducible_factor': has_irr,
        'noninteger_roots': real_nonint,
    }


def main():
    print("=" * 90)
    print("Fully-distinct (k1, k2, k3): diagnostic")
    print("=" * 90)
    print()

    # Small triples
    triples = []
    for k1 in range(1, 6):
        for k2 in range(k1 + 1, 7):
            for k3 in range(k2 + 1, 8):
                triples.append((k1, k2, k3))

    print(f"{'k1':>3} {'k2':>3} {'k3':>3} | {'factor degrees':>20} | "
          f"{'noninteger?':>12} | {'smallest (approx.)':>18}")
    print("-" * 90)

    results = []
    for (k1, k2, k3) in triples:
        r = analyze(k1, k2, k3)
        deg_str = ",".join(str(d) for d in r['factor_degrees'])
        nonint = "yes" if r['has_irreducible_factor'] else "no"
        smallest = f"{r['noninteger_roots'][0]:.6f}" if r['noninteger_roots'] else "-"
        print(f"{k1:>3} {k2:>3} {k3:>3} | {deg_str:>20} | "
              f"{nonint:>12} | {smallest:>18}")
        results.append(r)

    # Summary
    print()
    print("=" * 90)
    print("Summary")
    print("=" * 90)
    n_total = len(results)
    n_nonint = sum(1 for r in results if r['has_irreducible_factor'])
    print(f"Total triples: {n_total}")
    print(f"With noninteger root: {n_nonint}")
    print()
    print("If all sampled triples have a noninteger root, this suggests the")
    print("fully-distinct case can be attacked uniformly. A sample with only")
    print("integer roots would refute uniform non-integrality of the quotient.")

    # Show the smallest example's polynomial
    if results:
        r = results[0]
        print()
        print("=" * 90)
        print(f"Example: (k1, k2, k3) = {r['k']}")
        print("=" * 90)
        print(f"g(x) = {r['g'].as_expr()}")
        print(f"factor degrees: {r['factor_degrees']}")


if __name__ == "__main__":
    main()
