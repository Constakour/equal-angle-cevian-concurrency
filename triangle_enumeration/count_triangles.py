"""Generate the odd-parameter triangle counts in two-column b-file format."""

import argparse
from pathlib import Path
import sys


def triangle_count(n: int) -> int:
    """Return the number of drawn triangles for n >= 1 (2*n-1 cevians per vertex)."""
    if n < 1:
        raise ValueError("n must be positive")
    return 32 * n**3 - 18 * n**2 - 3 * n + 5 - 12 * (n % 5 == 0)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--terms", type=int, default=1000, help="number of terms (default 1000)")
    parser.add_argument("--output", type=Path, help="output path (default standard output)")
    args = parser.parse_args()
    if args.terms < 1:
        parser.error("--terms must be positive")

    rows = (f"{n} {triangle_count(n)}\n" for n in range(1, args.terms + 1))
    if args.output is None:
        sys.stdout.writelines(rows)
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="ascii", newline="\n") as output:
            output.writelines(rows)


if __name__ == "__main__":
    main()
