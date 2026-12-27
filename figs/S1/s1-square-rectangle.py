"""S1, Chapter 10, fig:square-rectangle. Shapes on a grid of dots: (a) a rectangle 5 by 3, (b) a square 3 by 3, (c) a square that stands on a corner.

Method: the corners sit on the dots of the grid, one unit apart; the side lengths are counted from the dots and checked, and the turned square has 4 sides of the same length because each side goes 2 across and 2 up.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

U = 0.7


def dots(x0, y0, cols, rows):
    return "".join(f"\\fill[muted] {pt(x0 + c * U, y0 + r * U)} circle (0.04);\n" for c in range(cols + 1) for r in range(rows + 1))


def side(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


ALT = ("Three shapes on a grid of dots, with a dot at each corner. (a) A rectangle, 5 steps long and 3 steps high. "
       "(b) A square, 3 steps long and 3 steps high. (c) A square that stands on one corner.")


@figure("s1-square-rectangle", alt=ALT)
def tikz(_canvas) -> str:
    o = dots(0, 0, 5, 4) + dots(4.55, 0, 4, 4) + dots(8.9, 0, 4, 4)
    rect = [(0, 0), (5, 0), (5, 3), (0, 3)]
    sq = [(0, 0), (3, 0), (3, 3), (0, 3)]
    turned = [(2, 0), (4, 2), (2, 4), (0, 2)]
    for shape, x0 in [(rect, 0), (sq, 4.55), (turned, 8.9)]:
        pts = [(x0 + a * U, b * U) for a, b in shape]
        o += poly(pts, "accent!20") + corners(pts, 0.08)
    lens = [side(rect[k], rect[(k + 1) % 4]) for k in range(4)]
    assert lens == [5, 3, 5, 3]
    assert len({side(sq[k], sq[(k + 1) % 4]) for k in range(4)}) == 1
    assert len({round(side(turned[k], turned[(k + 1) % 4]), 9) for k in range(4)}) == 1
    o += text(2.5 * U, -0.35, "$5$", "\\large") + text(5 * U + 0.3, 1.5 * U, "$3$", "\\large")
    o += text(4.55 + 1.5 * U, -0.35, "$3$", "\\large") + text(4.55 + 3 * U + 0.3, 1.5 * U, "$3$", "\\large")
    for k, x in enumerate([2.5 * U, 4.55 + 2 * U, 8.9 + 2 * U]):
        o += text(x, -1.0, f"({'abc'[k]})")
    return scaled(o, SCALE)
