"""Exercise the repeated-exponent cubic and run its original diagnostic."""
from pathlib import Path
import runpy


def main():
    script = Path(__file__).resolve().parents[1] / "scripts/check_aa_b.py"
    diagnostic = runpy.run_path(str(script))
    polynomial = diagnostic["cubic_poly"](2, 1)
    assert polynomial.all_coeffs() == [1, -25, 190, -416]
    assert diagnostic["integer_roots"](polynomial) == []
    print("(a,b)=(2,1): exact cubic and integer-root search match", flush=True)
    diagnostic["main"]()


if __name__ == "__main__":
    main()
