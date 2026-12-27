"""S11, Chapter 3, fig:lik-three-copies. 3(x + 2) as three looped copies of x + 2 (one x tile and two unit tiles
in each row); together 3 x tiles and 6 unit tiles, 3x + 6 (counted and asserted)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

K, A, B = 3, 1, 2


ALT = ("Three looped rows, one under the other. Each row holds one long tile x and two unit tiles and has the "
       "label x plus 2 beside it.")


@figure("s11-lik-three-copies", alt=ALT)
def tikz(_canvas) -> str:
    out = ""
    nx = nu = 0
    for r in range(K):
        y = r * (TU + 0.25)
        x = 0.0
        out += tile(x, y, "x", vertical=False)[0]
        nx += 1
        x += TX + 0.1
        for _ in range(B):
            out += tile(x, y, "1")[0]
            nu += 1
            x += TU + 0.1
        out += loop(-0.08, y - 0.07, x - 0.02, y + TU + 0.07)
        out += text(x + 0.15, y + TU / 2, f"${lin(A, B)}$", anchor="west")
    assert (nx, nu) == (K * A, K * B)
    return out
