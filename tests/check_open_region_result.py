"""Exercise the exact zero mode and reduced polynomial, then run the diagnostic."""
from pathlib import Path
import runpy

from sympy import Poly


def main():
    script = Path(__file__).resolve().parents[1] / "scripts/check_open_region.py"
    diagnostic = runpy.run_path(str(script))
    quotient = diagnostic["quotient_matrix"](4, 5, 6)
    assert quotient.shape == (6, 6)
    assert [sum(row) for row in quotient.tolist()] == [0] * 6
    polynomial = diagnostic["quintic"](quotient)
    assert polynomial.all_coeffs() == [1, -326, 41615, -2598178, 79348080, -949024800]
    has_noninteger_root = diagnostic["has_noninteger_root"]
    x = diagnostic["x"]
    assert has_noninteger_root(polynomial)
    assert has_noninteger_root(Poly((x - 1)**2 * (x**2 - 2) * (x + 3), x))
    assert has_noninteger_root(Poly((x**2 + 1) * (x - 1) * (x - 2) * (x - 3), x))
    assert not has_noninteger_root(Poly(x * (x - 1)**2 * (x + 2) * (x - 3), x))
    assert not has_noninteger_root(Poly((x - 1) * (x - 2) * (x - 3) * (x - 4) * (x - 5), x))
    print("(4,5,6): zero row sums, exact quintic and root classification match", flush=True)
    diagnostic["main"]()


if __name__ == "__main__":
    main()
