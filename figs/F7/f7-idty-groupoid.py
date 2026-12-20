"""F7, Chapter 11, fig:idty-groupoid. The groupoid laws of paths: composition, inverse and associativity.

A path is a list of samples of a curve, trans joins two lists whose ends meet, and sym reverses a list. The program
checks the ends of each composite: trans(p, q) runs from the start of p to the end of q, trans(p, sym(p)) is a loop
at w, and the two ways to compose p, q and r give the same list of samples. The middle panel draws sym(p) as the
mirror image of p below it, so that the loop shows.
"""

import numpy as np

from f7idty import bezier, mid_arrow
from mhb.figlib import FULL, figure

H = 1.6
X0 = (0.1, 1.85, 3.5)          # the left end of each panel


def trans(p, q):
    assert np.allclose(p[-1], q[0]), "the end of p is the start of q"
    return np.vstack([p, q[1:]])


def sym(p):
    return p[::-1]


def panel1(x0):
    w, x, y = (x0 + 0.15, 0.85), (x0 + 0.75, 1.3), (x0 + 1.35, 0.85)
    p = bezier(w, (x0 + 0.35, 1.25), x)
    q = bezier(x, (x0 + 1.15, 1.25), y)
    return w, x, y, p, q


def panel2(x0):
    w, x = (x0 + 0.2, 0.85), (x0 + 1.2, 0.85)
    p = bezier(w, (x0 + 0.7, 1.45), x)
    back = sym(p * [1, -1] + [0, 2 * w[1]])      # p reversed, drawn mirrored below p so that the loop shows
    return w, x, p, back


def panel3(x0):
    pts = [(x0 + 0.15, 0.8), (x0 + 0.6, 1.25), (x0 + 1.2, 1.25), (x0 + 1.65, 0.8)]
    ctl = [(x0 + 0.25, 1.15), (x0 + 0.9, 1.45), (x0 + 1.55, 1.15)]
    return pts, [bezier(pts[i], ctl[i], pts[i + 1]) for i in range(3)]


w1, x1, y1, p1, q1 = panel1(X0[0])
assert np.allclose(trans(p1, q1)[0], w1) and np.allclose(trans(p1, q1)[-1], y1)
w2, x2, p2, s2 = panel2(X0[1])
assert np.allclose(trans(p2, sym(p2))[0], w2) and np.allclose(trans(p2, sym(p2))[-1], w2)
pts3, (p3, q3, r3) = panel3(X0[2])
assert np.array_equal(trans(trans(p3, q3), r3), trans(p3, trans(q3, r3)))
ALT = ("Three panels. Left: a path p from w to x and a path q from x to y, and below them their composite trans of p "
       "and q from w to y. Middle: a path p from w to x above and the path sym of p from x back to w below; the loop "
       "they make at w is shaded, and the equation trans of p and sym of p equals refl w is written below. Right: three "
       "paths p, q, r in a row from w to z, and below the equation of associativity.")


def lab(c, pts, t, pos, color="series1", at=0.5):
    c.label(pts[int(at * (len(pts) - 1))], t, pos=pos, color=color, size="footnotesize")


@figure("f7-idty-groupoid", size=(FULL, H), alt=ALT)
def groupoid(c):
    c.view(0, FULL, 0, H)
    comp = trans(p1, q1)
    low = bezier(w1, (X0[0] + 0.75, 0.35), y1)
    for cur, t, pos in ((p1, "p", "above left"), (q1, "q", "above right")):
        c.curve(cur, color="series1", width=0.9)
        mid_arrow(c, cur, color="series1")
        lab(c, cur, t, pos)
    c.curve(low, color="series2", width=0.9)
    mid_arrow(c, low, color="series2")
    lab(c, low, r"\mathrm{trans}(p, q)", "below", color="series2")
    c.points([comp[0], x1, comp[-1]], ["w", "x", "y"], pos=["left", "above", "right"])

    c.region(np.vstack([p2, s2]), color="series1", k=0.75)
    c.curve(p2, color="series1", width=0.9)
    mid_arrow(c, p2, color="series1")
    lab(c, p2, "p", "above")
    c.curve(s2, color="series2", width=0.9)
    mid_arrow(c, s2, color="series2")
    lab(c, s2, r"\mathrm{sym}(p)", "below", color="series2")
    c.points([w2, x2], ["w", "x"], pos=["left", "right"])
    c.label((X0[1] + 0.7, 0.1), r"\mathrm{trans}(p, \mathrm{sym}(p)) = \mathrm{ref\mkern1mu l}_w", pos="center",
            size="scriptsize")

    for cur, t, pos in ((p3, "p", "above left"), (q3, "q", "above"), (r3, "r", "above right")):
        c.curve(cur, color="series1", width=0.9)
        mid_arrow(c, cur, color="series1")
        lab(c, cur, t, pos)
    c.points(pts3, ["w", "x", "y", "z"], pos=["left", "below", "below", "right"])
    c.label((X0[2] + 0.9, 0.45), r"\mathrm{trans}(\mathrm{trans}(p, q), r)", pos="center", size="scriptsize")
    c.label((X0[2] + 0.9, 0.22), r"= \mathrm{trans}(p, \mathrm{trans}(q, r))", pos="center", size="scriptsize")
