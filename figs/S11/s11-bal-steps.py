"""S11, Chapter 5, fig:bal-steps. The solution of 3x + 4 = x + 10 as four level scales (a) to (d). On each scale the
crossed items are taken from both pans to give the next scale; from (c) to (d) both pans are halved. The program
checks that each scale is level for x = 3 and that each step follows from the crossed items."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11_bal import *

STEPS = [((3, 4, 1, 10), (1, 0)), ((2, 4, 0, 10), (0, 4)), ((2, 0, 0, 6), (0, 0)), ((1, 0, 0, 3), (0, 0))]
X, ROW = 3, 4.3


def tikz() -> str:
    items = []
    for k, ((a, b, c, d), cross) in enumerate(STEPS):
        assert a * X + b == c * X + d
        if k + 1 < len(STEPS) and cross != (0, 0):
            a2, b2, c2, d2 = STEPS[k + 1][0]
            assert (a2, b2, c2, d2) == (a - cross[0], b - cross[1], c - cross[0], d - cross[1])
        code, w = scale_panel(a, b, c, d, cross_left=cross, cross_right=cross)
        items.append((code, w, eq(a, b, c, d)))
    assert STEPS[3][0] == tuple(v // 2 for v in STEPS[2][0])
    out = panels(items[:2], gap=1.0, ycap=-0.2, start="a")
    out += f"\\begin{{scope}}[yshift={-ROW:.2f}cm]\n" + panels(items[2:], gap=1.0, ycap=-0.2, start="c") + "\\end{scope}\n"
    return out
