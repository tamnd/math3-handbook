"""S11, Chapter 3, fig:lik-zero-pairs. 3x + 2 - x - 5 with tiles: (a) the tiles, (b) each -x and -1 tile next to a
tile of the same shape, the zero pairs looped, (c) what is left. The counts are computed: 3 - 1 = 2 x tiles and
2 - 5 = -3, three -1 tiles."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from _s11_lik import small_neg

from mhb.figlib import figure  # noqa: E402

POS_X, NEG_X, POS_U, NEG_U = 3, 1, 2, 5
G = 0.12


ALT = ("(a), 3x plus 2 minus x minus 5: 3 long tiles x, 1 dashed tile minus x, 2 unit tiles and 5 dashed tiles "
       "minus 1. (b), zero pairs: one loop around a tile x and the tile minus x, and two loops, each around a unit "
       "tile and a tile minus 1. (c), 2x minus 3: 2 long tiles x and 3 dashed tiles minus 1.")


@figure("s11-lik-zero-pairs", alt=ALT)
def tikz(_canvas) -> str:
    nx, nu = POS_X - NEG_X, POS_U - NEG_U
    assert (nx, nu) == (2, -3)
    a1, w1, _ = tiles(0, 0, ["x"] * POS_X + ["-x"] * NEG_X + ["1"] * POS_U)      # the -1 tiles get their own columns
    a2, w2, _ = tiles(w1 + 0.1, 0, ["-1"] * NEG_U)
    a, wa = a1 + a2, w1 + 0.1 + w2
    # (b): pairs stand in columns: a coloured tile under its opposite
    b, x = "", 0.0
    for i in range(POS_X):
        b += tile(x, 0, "x")[0]
        if i < NEG_X:
            b += tile(x + TU + 0.06, 0, "-x")[0]
            b += loop(x - 0.06, -0.06, x + 2 * TU + 0.12, TX + 0.06)
            x += TU + 0.06
        x += TU + G + 0.1
    for i in range(NEG_U):
        b += tile(x, 0, "-1")[0]
        if i < POS_U:
            b += tile(x, TU + 0.08, "1")[0]
            b += loop(x - 0.06, -0.06, x + TU + 0.06, 2 * TU + 0.14)
        x += TU + G + 0.06
    wb = x - G - 0.06
    c, wc, _ = tiles(0, 0, ["x"] * nx + ["-1"] * (-nu))
    return small_neg(panels([(a, wa, f"${lin(POS_X, POS_U)} - x - {NEG_U}$"), (b, wb, "zero pairs"), (c, wc, f"${lin(nx, nu)}$")],
                  gap=1.0, ycap=-0.2))
