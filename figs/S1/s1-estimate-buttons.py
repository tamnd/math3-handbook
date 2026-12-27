"""S1, Chapter 9, fig:estimate-buttons. A tray with 47 buttons. A dashed ring holds a group of 10 of them.

Method: the places come from a grid that is moved a little with a fixed seed; the dashed ring is a fixed ellipse, 10 places are chosen wholly inside it and 37 wholly outside it; both counts are checked.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403

from mhb.figlib import figure  # noqa: E402

SCALE = 1.0  # drawn at print size: the width in the text is the drawn width

N = 47
GROUP = 10


BOX_W, BOX_H = 12.0, 4.2
R = 0.25 * 0.95  # the radius of a button


CX, CY, RX, RY = 2.0, 2.1, 1.65, 1.75  # the dashed ring


def norm(p, d):
    return ((p[0] - CX) / (RX + d)) ** 2 + ((p[1] - CY) / (RY + d)) ** 2


def places():
    """A grid of places 0.72 by 0.62 apart over the tray, each moved a little; 10 are chosen from the places wholly
    inside the ring and 37 from the places wholly outside it."""
    import random
    rng = random.Random(7)
    grid = []
    for c in range(16):
        for r in range(6):
            x = 0.5 + c * 0.733 + (rng.random() - 0.5) * 0.16
            y = 0.5 + r * 0.64 + (rng.random() - 0.5) * 0.12
            grid.append((x, y))
    inner = [p for p in grid if norm(p, -R - 0.08) < 1]
    outer = [p for p in grid if norm(p, R + 0.08) > 1]
    return rng.sample(inner, GROUP), rng.sample(outer, N - GROUP)


ALT = ("A tray with many loose buttons. A dashed ring near the left end holds 10 of them.")


@figure("s1-estimate-buttons", alt=ALT)
def tikz(_canvas) -> str:
    near, far = places()
    pts = near + far
    assert all(norm(p, 0) < 1 for p in near) and all(norm(p, 0) > 1 for p in far)
    check_count("buttons", len(pts), N)
    check_count("buttons in the ring", len(near), GROUP)
    o = frame_box(0, 0, BOX_W, BOX_H, "ink", width="1pt", fill="accent!8")
    for x, y in pts:
        o += button(x, y, 0.95)
    o += f"\\draw[accent,line width=1.3pt,dash pattern=on 4pt off 2pt] {pt(CX, CY)} ellipse ({f(RX)} and {f(RY)});\n"
    return scaled(o, SCALE)
