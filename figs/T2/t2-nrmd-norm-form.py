"""T2, Chapter 2, fig:nrmd-norm-form. The curves |x^2 - 2y^2| = 1, 2, 7 with their lattice points.

The program finds all lattice points of the three curves in the window and checks the list for m = 1 against the powers
of the unit 1 + sqrt 2, up to sign.
"""

import math

from mhb.figlib import WIDE, figure

XM, YM = 6, 4
PTS = {m: sorted((x, y) for x in range(-XM, XM + 1) for y in range(-YM, YM + 1) if abs(x * x - 2 * y * y) == m)
       for m in (1, 2, 7)}
units, p = set(), (1, 0)
for _ in range(4):
    units |= {(s * p[0], t * p[1]) for s in (1, -1) for t in (1, -1)}
    p = (p[0] + 2 * p[1], p[0] + p[1])
assert {q for q in units if abs(q[0]) <= XM and abs(q[1]) <= YM} == set(PTS[1])
assert [len(PTS[m]) for m in (1, 2, 7)] == [10, 10, 16]

ALT = ("Three pairs of hyperbolas with the same slanted asymptotes. On the inner curves, m = 1, lie the points "
       "(1, 0), (1, 1), (3, 2) and their mirror images. On the curves for m = 2 lie (0, 1), (2, 1), (4, 3), and on the "
       "curves for m = 7 lie (3, 1), (1, 2), (5, 3), (5, 4), with their mirror images.")

XE, YE = 6.3, 4.4
STYLE = {1: ("series1", "solid"), 2: ("series2", "dashed"), 7: ("series3", "dotted")}


def branches(m):
    """The parts of the four branches of |x^2 - 2y^2| = m inside the window."""
    ty = min(YE, math.sqrt((XE * XE - m) / 2))
    tx = min(XE, math.sqrt(2 * YE * YE - m))
    n = 80
    for s in (1, -1):
        yield [(s * math.sqrt(m + 2 * y * y), y) for y in (-ty + 2 * ty * i / n for i in range(n + 1))]
        yield [(x, s * math.sqrt((x * x + m) / 2)) for x in (-tx + 2 * tx * i / n for i in range(n + 1))]


@figure("t2-nrmd-norm-form", size=(WIDE, 2.9), alt=ALT)
def plot(c):
    c.view(-XE - 0.1, XE + 1.7, -YE - 0.1, YE + 0.1)
    c.axes(-XE, XE, -YE, YE, xlabel="x", ylabel="y", yticks=[-4, 4], over=0.2)
    for x in range(-XM, XM + 1):
        for y in range(-YM, YM + 1):
            c.point((x, y), color="light", r=0.8)
    for m, (col, dash) in STYLE.items():
        for b in branches(m):
            c.curve(b, color=col, width=1.0, dash=dash)
        for q in PTS[m]:
            c.point(q, color=col, r=2.0)
    for i, (m, (col, dash)) in enumerate(STYLE.items()):
        y = 1.6 - 0.8 * i + 0.8
        c.segment((XE + 0.55, y), (XE + 1.35, y), color=col, width=1.0, dash=dash)
        c.label((XE + 1.35, y), f"m = {m}", pos="right", size="footnotesize")
