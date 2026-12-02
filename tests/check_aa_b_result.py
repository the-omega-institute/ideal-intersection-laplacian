"""Exercise the repeated-exponent cubic and run its original diagnostic."""
from pathlib import Path
import runpy

from sympy import Poly


def main():
    script = Path(__file__).resolve().parents[1] / "scripts/check_aa_b.py"
    diagnostic = runpy.run_path(str(script))
    polynomial = diagnostic["cubic_poly"](2, 1)
    assert polynomial.all_coeffs() == [1, -25, 190, -416]
    assert diagnostic["integer_roots"](polynomial) == []
    assert diagnostic["factorization_info"](polynomial) == ([(polynomial, 1, 3)], True)
    x = diagnostic["x"]
    linear = Poly(x - 2, x, domain="ZZ")
    assert diagnostic["factorization_info"](linear**3) == ([(linear, 3, 1)], False)
    print("(a,b)=(2,1): exact cubic, integer-root search and factorization match", flush=True)
    diagnostic["main"]()


if __name__ == "__main__":
    main()
