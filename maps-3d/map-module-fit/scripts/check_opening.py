"""Check the common rectangle of two coplanar openings, in metres."""
import argparse
from math import isfinite


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ("--a", "--b"):
        parser.add_argument(flag, type=float, nargs=4, required=True,
                            metavar=("LEFT", "BOTTOM", "RIGHT", "TOP"))
    parser.add_argument("--load", type=float, nargs=2, required=True,
                        metavar=("WIDTH", "HEIGHT"))
    parser.add_argument("--margin", type=float, default=0, help="clearance per side")
    args = parser.parse_args()
    a, b = args.a, args.b
    if not all(map(isfinite, [*a, *b, *args.load, args.margin])):
        parser.error("all measurements must be finite")
    if min(args.load) <= 0 or args.margin < 0:
        parser.error("expected positive load dimensions and nonnegative margin")
    for left, bottom, right, top in (a, b):
        if right <= left or top <= bottom:
            parser.error("expected left < right and bottom < top")

    fits = True
    for i, axis in enumerate(("width", "height")):
        span = max(0.0, min(a[i + 2], b[i + 2]) - max(a[i], b[i]))
        needed = args.load[i] + 2 * args.margin
        delta = span - needed
        if abs(delta) <= 1e-9:
            delta = 0.0
        print(f"{axis}: common={span:.6f} required={needed:.6f} spare={delta:.6f} m")
        fits = fits and span > 0 and delta >= 0
    return 0 if fits else 1


if __name__ == "__main__":
    raise SystemExit(main())
