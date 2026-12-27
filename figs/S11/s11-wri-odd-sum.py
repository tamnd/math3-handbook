"""S11, Chapter 2, fig:wri-odd-sum. Two odd numbers 2a + 1 = 7 and 2b + 1 = 5 as pairs of dots with one single dot
each. The two single dots, framed, make a new pair; the program asserts 7 + 5 = 2(a + b + 1)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *

from mhb.figlib import figure  # noqa: E402

A, B = 3, 2
D = 0.5


def dot2(x, y, fill):
    return f"\\filldraw[draw=ink, fill={fill}, line width={VECTOR}pt] ({x:.2f},{y:.2f}) circle (0.17);\n"


ALT = ("Counters in two rows. On the left 3 pairs and one grey counter, 2a plus 1 equals 7. On the right 2 pairs "
       "and one grey counter, 2b plus 1 equals 5. A frame marked a new pair holds the two grey counters. Beside it "
       "stands sum equals 12 equals 2 times 6.")


@figure("s11-wri-odd-sum", alt=ALT)
def tikz(_canvas) -> str:
    out = ""
    for k in range(A):
        out += dot2(k * D, 0, "accent!35") + dot2(k * D, D, "accent!35")
    out += dot2(A * D, 0, "muted!60")
    out += text(A * D / 2, -0.5, f"$2a + 1 = {2 * A + 1}$")
    x0 = (A + 1) * D + 0.5
    out += dot2(x0, D, "muted!60")
    for k in range(B):
        out += dot2(x0 + (k + 1) * D, 0, "accent!35") + dot2(x0 + (k + 1) * D, D, "accent!35")
    out += text(x0 + (B + 1) * D / 2, -0.5, f"$2b + 1 = {2 * B + 1}$")
    out += f"\\draw[accent, line width={VECTOR}pt, rounded corners=4pt] ({A * D - 0.22:.2f},-0.22) rectangle ({x0 + 0.22:.2f},{D + 0.22:.2f});\n"
    out += text((A * D + x0) / 2, D + 0.5, "a new pair", size="\\small")
    s = 2 * A + 1 + 2 * B + 1
    assert s == 2 * (A + B + 1)
    out += text(x0 + (B + 1) * D + 0.6, D / 2, f"sum $= {s} = 2 \\cdot {A + B + 1}$", anchor="west")
    return out
