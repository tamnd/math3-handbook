"""S11, Chapter 3, fig:lik-minus-bracket. -(x - 4) with tiles: (a) the tiles of x - 4, (b) each tile turned into
its opposite, -x + 4. The number of unit tiles is the same in both panels."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

B = 4


ALT = ("Left, (a), x minus 4: one long tile x and four dashed tiles minus 1. Right, (b), the opposite, minus x "
       "plus 4: one long dashed tile minus x and four unit tiles.")


@figure("s11-lik-minus-bracket", alt=ALT)
def tikz(_canvas) -> str:
    a, wa, _ = tiles(0, 0, ["x"] + ["-1"] * B, per_row=1, vertical=False)
    b, wb, _ = tiles(0, 0, ["-x"] + ["1"] * B, per_row=1, vertical=False)
    assert abs(wa - wb) < 1e-9
    return panels([(a, wa, f"$x - {B}$"), (b, wb, f"$-(x - {B}) = -x + {B}$")], gap=1.4, ycap=-0.2)
