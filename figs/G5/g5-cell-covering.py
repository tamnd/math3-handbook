"""G5, Chapter 8, fig:cell-covering. A double covering of M_2 by M_3.

Both surfaces are drawn as in fig:shom-opening, seen from slightly above: the outline is the superellipse
|x / A|^4 + |y / B|^4 = 1, and each hole is drawn by the two lips of the torus picture, scaled by S. Above stands M_3
with holes at x = -2, 0, 2; the vertical axis through the middle hole is a dashed line, with a curved arrow for the
rotation by pi. Below stands M_2 with holes at x = -1, 1, and an arrow p joins them. The rotation (x, y, z) ->
(-x, -y, z) maps the set of holes {-2, 0, 2} to itself, swapping the outer two, and its axis x = y = 0 lies inside the
middle hole, so it has no fixed point on the surface. The program checks this and chi(M_3) = -4 = 2 chi(M_2).
"""

import numpy as np

from mhb.figlib import FULL, figure

S = 1.25
LIP_UP = (0.06, 0.42, 0.17, 200, 340)       # centre offset, semi-axes and angles of the upper lip, as in fig:shom-opening
LIP_LO = (-0.07, 0.34, 0.12, 25, 155)
TOP = dict(holes=(-2.0, 0.0, 2.0), A=3.05, B=0.95, y=1.6)
BOT = dict(holes=(-1.0, 1.0), A=2.05, B=0.95, y=-1.0)


def chi(g):
    return 2 - 2 * g


assert chi(len(TOP["holes"])) == -4 == 2 * chi(len(BOT["holes"]))
assert sorted(-x for x in TOP["holes"]) == sorted(TOP["holes"])      # the rotation permutes the holes
assert TOP["holes"][0] == -TOP["holes"][2] and TOP["holes"][1] == 0
# the axis point (0, 0) of the middle hole lies between the two lips, inside the hole
assert LIP_LO[0] * S < 0 < LIP_UP[0] * S + LIP_UP[2] * S
# the holes stay inside the outline and apart from each other
for sp in (TOP, BOT):
    for x in sp["holes"]:
        assert (abs(x) + LIP_UP[1] * S) / sp["A"] < 0.85
    hs = sp["holes"]
    assert all(hs[i + 1] - hs[i] > 2 * LIP_UP[1] * S + 0.4 for i in range(len(hs) - 1))

ALT = ("Two surfaces drawn flat, one above the other. Above: a surface with three holes in a row, with a dashed "
       "vertical axis through the middle hole and a curved arrow for a half turn about it. Below: a surface with two "
       "holes. An arrow labelled p goes down from the upper surface to the lower one.")


def ellipse(cx, cy, rx, ry, a0=0, a1=360, n=120):
    t = np.radians(np.linspace(a0, a1, n))
    return np.stack([cx + rx * np.cos(t), cy + ry * np.sin(t)], axis=1)


def surface(c, sp):
    t = np.linspace(0, 2 * np.pi, 241)
    x = sp["A"] * np.sign(np.cos(t)) * np.abs(np.cos(t)) ** 0.5
    y = sp["y"] + sp["B"] * np.sign(np.sin(t)) * np.abs(np.sin(t)) ** 0.5
    pts = np.stack([x, y], axis=1)
    c.region(pts, color="accent", k=0.9)
    c.path(pts, color="ink", width=0.8, closed=True)
    for h in sp["holes"]:
        dy, rx, ry, a0, a1 = LIP_UP
        c.path(ellipse(h, sp["y"] + dy * S, rx * S, ry * S, a0, a1), color="ink", width=0.8)
        dy, rx, ry, a0, a1 = LIP_LO
        c.path(ellipse(h, sp["y"] + dy * S, rx * S, ry * S, a0, a1), color="ink", width=0.8)


@figure("g5-cell-covering", size=(FULL * 0.8, 2.6), alt=ALT)
def plot(c):
    surface(c, TOP)
    surface(c, BOT)
    y0 = TOP["y"]
    c.segment((0, y0 - 0.15), (0, y0 + 1.25), color="muted", width=0.7, dash="dashed")
    c.path(ellipse(0, y0 + 1.1, 0.3, 0.08, 200, 520), color="accent", width=1.0, arrow="->")
    c.label((0.3, y0 + 1.1), r"\pi", pos="right", size="footnotesize")
    c.label((TOP["A"], y0 + 0.6), "M_3", pos="right", size="footnotesize")
    c.label((BOT["A"], BOT["y"] + 0.6), "M_2", pos="right", size="footnotesize")
    c.arrow((0, y0 - 1.0), (0, BOT["y"] + 1.0), label="p", at=0.5, pos="right")
    c.view(-3.4, 3.7, -2.1, 3.0)
