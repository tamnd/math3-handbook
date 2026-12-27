"""S11, Chapter 2, fig:wri-machines. The same two steps in two orders, for n = 5. (a) Add 3, then double: the
program computes 8 on the belt and 16 out, that is 2(n + 3). (b) Double, then add 3: 10 on the belt and 13 out, that
is 2n + 3. The asserts check both values."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

N = 5
W, GAP = 1.35, 1.0


def row(y, steps, mid, end):
    out = machine(0.6, y, steps, f"{N}", f"{end}", w=W, gap=GAP)
    xm = 0.6 + GAP + W + GAP / 2
    out += f"\\node[accent!80!black, above, font=\\large] at ({xm - 0.1:.3f},{y + 0.05:.3f}) {{${mid}$}};\n"
    return out


ALT = ("Two rows of machines. (a), add 3, then double: 5 goes into the machine plus 3, 8 goes on into the machine "
       "times 2, and 16 comes out, 2 times the bracket n plus 3. (b), double, then add 3: 5 goes into the machine "
       "times 2, 10 goes on into the machine plus 3, and 13 comes out, 2n plus 3.")


@figure("s11-wri-machines", alt=ALT)
def tikz(_canvas) -> str:
    assert (N + 3, 2 * (N + 3)) == (8, 16) and (2 * N, 2 * N + 3) == (10, 13)
    cx = (0.6 + machine_width(2, W, GAP)) / 2
    out = row(0, ["+\\,3", "\\times 2"], N + 3, 2 * (N + 3))
    out += text(cx, -1.0, "(a) add $3$, then double: $2(n + 3)$", anchor="north")
    out += row(-2.6, ["\\times 2", "+\\,3"], 2 * N, 2 * N + 3)
    out += text(cx, -3.6, "(b) double, then add $3$: $2n + 3$", anchor="north")
    return out
