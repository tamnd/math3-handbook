"""F7, Chapter 11, fig:idty-groupoid-model. The universe of the groupoid model near the object Bool.

The object Bool has the two bijections of a set of two elements as its loops: the identity and the swap. The program
lists the permutations of {0, 1} and fills the table of their composition from them, and checks that the swap
composed with itself is the identity, so the two loops form the group with two elements.
"""

from f7idty import compose, loop, mid_arrow, perms
from mhb.figlib import FULL, figure

H = 1.45
P = perms(2)
NAMES = {(0, 1): r"\mathrm{id}", (1, 0): r"\mathrm{swap}"}
TABLE = [[compose(g, f) for f in P] for g in P]
assert P == [(0, 1), (1, 0)] and TABLE == [[(0, 1), (1, 0)], [(1, 0), (0, 1)]]
assert compose((1, 0), (1, 0)) == (0, 1)
ALT = ("On the left the object Bool, a point with two loops: the identity loop and the swap loop. In the middle the "
       "two elements false and true of Bool with the swap drawn as two crossing arrows. On the right the table of "
       "composition: id after id is id, id after swap is swap, swap after id is swap, and swap after swap is id.")


@figure("f7-idty-groupoid-model", size=(FULL, H), alt=ALT)
def groupoid_model(c):
    c.view(0, FULL, 0, H)
    o = (0.95, 0.8)
    for (cx, cy), r, col, name, pos in (((0.6, 0.8), 0.35, "series1", NAMES[(0, 1)], "left"),
                                         ((1.3, 0.8), 0.35, "series2", NAMES[(1, 0)], "right")):
        pts = loop((cx, cy), r, o)
        c.curve(pts, color=col, width=0.9)
        mid_arrow(c, pts, color=col, at=0.5)
        c.label(pts[len(pts) // 2], name, pos=pos, color=col, size="footnotesize")
    c.point(o, r=2.2)
    c.label((o[0], 0.25), r"\mathrm{Bool}", pos="center")
    xl, xr, ys = 2.35, 3.05, (1.0, 0.4)
    for k, word in enumerate(("false", "true")):
        c.point((xl, ys[k]), rf"\mathrm{{{word}}}", pos="left")
        c.point((xr, ys[k]), rf"\mathrm{{{word}}}", pos="right")
    for i, j in enumerate(P[1]):
        c.arrow((xl + 0.08, ys[i]), (xr - 0.08, ys[j]), color="series2", width=0.7)
    c.label(((xl + xr) / 2, 1.2), NAMES[(1, 0)], pos="center", color="series2", size="footnotesize")
    tx, ty, cw, rh = 4.0, 1.05, 0.5, 0.32
    c.label((tx, ty), r"\circ", pos="center", size="footnotesize")
    for k, f in enumerate(P):
        c.label((tx + (k + 1) * cw, ty), NAMES[f], pos="center", size="footnotesize")
        c.label((tx, ty - (k + 1) * rh), NAMES[f], pos="center", size="footnotesize")
    for i in range(2):
        for k in range(2):
            v = TABLE[i][k]
            c.label((tx + (k + 1) * cw, ty - (i + 1) * rh), NAMES[v], pos="center", size="footnotesize",
                    color="series1" if v == (0, 1) else "series2")
    c.segment((tx - 0.25, ty - rh / 2), (tx + 2.5 * cw, ty - rh / 2), color="muted", width=0.4)
    c.segment((tx + cw / 2, ty + rh / 2), (tx + cw / 2, ty - 2.5 * rh), color="muted", width=0.4)
