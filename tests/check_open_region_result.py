"""Exercise the exact zero mode and reduced polynomial, then run the diagnostic."""
from pathlib import Path
import runpy


def main():
    script = Path(__file__).resolve().parents[1] / "scripts/check_open_region.py"
    diagnostic = runpy.run_path(str(script))
    quotient = diagnostic["quotient_matrix"](4, 5, 6)
    assert quotient.shape == (6, 6)
    assert [sum(row) for row in quotient.tolist()] == [0] * 6
    polynomial = diagnostic["quintic"](quotient)
    assert polynomial.all_coeffs() == [1, -326, 41615, -2598178, 79348080, -949024800]
    print("(4,5,6): zero row sums and exact quintic match", flush=True)
    diagnostic["main"]()


if __name__ == "__main__":
    main()
