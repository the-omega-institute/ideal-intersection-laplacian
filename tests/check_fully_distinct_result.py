"""Exercise an exact quotient entry and run the original diagnostic."""
from pathlib import Path
import runpy


def main():
    script = Path(__file__).resolve().parents[1] / "scripts/check_fully_distinct.py"
    diagnostic = runpy.run_path(str(script))
    quotient = diagnostic["quotient_matrix"](1, 2, 3)
    assert quotient.shape == (6, 6)
    assert list(quotient.row(0)) == [5, 0, 0, -2, -3, 0]
    print("(1,2,3): quotient dimensions and first row match", flush=True)
    diagnostic["main"]()


if __name__ == "__main__":
    main()
