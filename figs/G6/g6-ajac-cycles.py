"""G6, Chapter 7, fig:ajac-cycles. Four curves on a surface of genus 2 that form a canonical homology basis.

The surface is seen from above, as the outline of the union of two ellipses with a hole in each. The curve a_i is an
ellipse round the hole i on the side towards the reader, run counterclockwise. The curve b_i goes from the outline up
to the hole on the side towards the reader, and back on the other side of the surface (light). Where they cross, a_i
goes to the right and b_i goes up, so a_i . b_i = 1 for the normal vector that points to the reader. The program
checks that a_i and b_i cross once on the near side and that the curves of the two handles are disjoint.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

AX, BX, STEP = 1.3, 0.8, 2.1
CS = (-STEP / 2, STEP / 2)


def inside(p, cx):
    return ((p[0] - cx) / AX) ** 2 + (p[1] / BX) ** 2 < 1 - 1e-9


def outline():
    top, bot = [], []
    for cx in CS:
        for t in np.linspace(0, 2 * math.pi, 721)[:-1]:
            p = (cx + AX * math.cos(t), BX * math.sin(t))
            if not any(inside(p, o) for o in CS if o != cx):
                (top if p[1] > 0 else bot).append(p)
    return sorted(top, key=lambda p: -p[0]) + sorted(bot, key=lambda p: p[0])


def a_curve(cx):
    return [(cx + 0.78 * math.cos(t), 0.02 + 0.41 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 241)]


LIP = -0.115                                     # the lowest point of the hole


def b_curve(cx, side):
    """From the outline up to the hole; side = -1 on the near side, 1 on the far side (from the hole down)."""
    t = np.linspace(-math.pi / 2, math.pi / 2, 81)
    mid, half = (LIP - BX) / 2, (LIP + BX) / 2
    return [(cx + side * 0.13 * math.cos(s), mid + half * math.sin(s)) for s in t][::-side]


for cx in CS:
    A, B = a_curve(cx), b_curve(cx, -1)
    f = [((x - cx) / 0.78) ** 2 + ((y - 0.02) / 0.41) ** 2 - 1 for x, y in B]
    assert sum(u * v < 0 for u, v in zip(f, f[1:])) == 1 and f[0] > 0 > f[-1]      # b goes up, into the ellipse
    assert all(inside(p, cx) for p in A)
assert max(x for x, _ in a_curve(CS[0])) < 0 < min(x for x, _ in a_curve(CS[1]))

ALT = ("A surface with two holes seen from above. A solid closed curve a 1 goes counterclockwise round the left hole "
       "and a 2 round the right hole. A dashed curve b 1 goes up from the lower outline to the left hole and returns "
       "behind the surface, and b 2 does the same at the right hole.")


@figure("g6-ajac-cycles", size=(FULL * 0.85, 1.75), alt=ALT)
def plot(c):
    o = outline()
    c.region(o, color="muted", k=0.9)
    c.path(o, color="ink", width=0.8, closed=True)
    for i, cx in enumerate(CS, 1):
        t = np.radians(np.linspace(205, 335, 60))
        c.path(np.stack([cx + 0.46 * np.cos(t), 0.075 + 0.19 * np.sin(t)], axis=1), color="ink", width=0.8)
        t = np.radians(np.linspace(28, 152, 60))
        c.path(np.stack([cx + 0.36 * np.cos(t), -0.075 + 0.13 * np.sin(t)], axis=1), color="ink", width=0.8)
        a = a_curve(cx)
        c.path(a, color="series1", width=1.2, closed=True)
        c.path(a[56:62], color="series1", width=1.2, arrow="->")
        c.path(b_curve(cx, 1), color="series2", width=0.7, dash="dotted")
        b = b_curve(cx, -1)
        c.path(b, color="series2", width=1.3, dash="dashed")
        c.path(b[26:31], color="series2", width=1.3, arrow="->")
        c.label((cx + 0.55, 0.34), f"a_{i}", pos="above right", color="series1", gap=3)
        c.label((cx - 0.12, -0.6), f"b_{i}", pos="left", color="series2", gap=4)
