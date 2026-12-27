"""S11, Chapter 3, fig:lik-opening. A heap of algebra tiles in three panels: (a) the heap, (b) the tiles sorted by
shape with the zero pairs looped, (c) what is left. The counts of (b) and (c) are computed from the heap of (a):
3 x tiles and 1 -x tile leave 2x; 4 unit tiles and 2 -1 tiles leave 2."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from _s11_lik import small_neg

from mhb.figlib import figure  # noqa: E402

# the heap: (kind, x, y) placed by hand, in no order, with no overlaps
HEAP = [("x", 0.0, 0.3), ("1", 0.7, 1.4), ("-x", 1.2, 0.0), ("1", 0.6, 0.2), ("x", 2.0, 0.6), ("-1", 1.35, 1.75),
        ("1", 2.5, 0.1), ("x", 3.0, 0.5), ("-1", 0.1, 2.0), ("1", 2.65, 1.9)]
G = 0.12


ALT = ("(a), a heap: 3 long tiles x, 1 dashed long tile minus x, 4 unit tiles and 2 dashed tiles minus 1 lie "
       "mixed. (b), sorted: the long tiles stand in one row and the small tiles in another; a loop holds one x and "
       "the minus x, and a second loop holds two unit tiles and the two tiles minus 1. (c): 2 long tiles x and 2 "
       "unit tiles are left, 2x plus 2.")


@figure("s11-lik-opening", alt=ALT)
def tikz(_canvas) -> str:
    kinds = [k for k, _, _ in HEAP]
    nx = kinds.count("x") - kinds.count("-x")
    nu = kinds.count("1") - kinds.count("-1")
    assert (nx, nu) == (2, 2)
    heap = "".join(tile(x, y, k)[0] for k, x, y in HEAP)
    # (b) sorted: the x tiles in a row on top, the unit tiles in a row under them; the zero pairs are looped
    xs = sorted([k for k in kinds if k.endswith("x")], key=lambda k: k.startswith("-"))
    us = sorted([k for k in kinds if k.endswith("1")], key=lambda k: k.startswith("-"))
    srt = ""
    for i, k in enumerate(xs):
        srt += tile(i * (TU + G), 0.75, k)[0]
    for i, k in enumerate(us):
        srt += tile(i * (TU + G), 0.0, k)[0]
    px = kinds.count("-x")
    pu = kinds.count("-1")
    srt += loop((nx) * (TU + G) - 0.06, 0.69, (nx + 2 * px) * (TU + G) - G + 0.06, 0.75 + TX + 0.06)
    srt += loop((nu) * (TU + G) - 0.06, -0.06, (nu + 2 * pu) * (TU + G) - G + 0.06, TU + 0.06)
    wb = len(us) * (TU + G) - G
    left = tiles(0, 0, ["x"] * nx + ["1"] * nu)
    return small_neg(panels([(heap, 3.42, "a heap"), (srt, wb, "sorted"), (left[0], left[1], f"${lin(nx, nu)}$")],
                  gap=1.1, ycap=-0.2))
