"""G5, Chapter 9, fig:coh-klein. Two cocycles on the Delta complex of the Klein bottle.

The square of fig:shom-klein-delta: a runs to the right along the bottom and the top, b runs up the left side and
down the right side, and the diagonal c runs from (0, 0) to (1, 1). The triangles are sigma = [(0,0), (1,1), (1,0)]
and tau = [(0,0), (0,1), (1,1)], so d sigma = b - a + c and d tau = a - c + b. Panel (a) draws the cocycle
phi = a* + c* as the vertical line x = 1/2, which is a closed curve since (s, 0) is glued to (s, 1); it crosses a
and c once and misses b. Panel (b) shades the triangle sigma for the cochain sigma*. The program computes the
coboundaries from the faces, checks that phi is a cocycle with phi(a) = 1, that the line x = 1/2 meets the edges a,
c and b in 1, 1 and 0 points of the open edges, and that 2 sigma* = d b* - d a*.
"""

from collections import Counter

import numpy as np

from mhb.figlib import FULL, figure

ARROWS = {((0, 0), (1, 0)): "a", ((0, 1), (1, 1)): "a", ((0, 0), (0, 1)): "b", ((1, 1), (1, 0)): "b",
          ((0, 0), (1, 1)): "c"}
TRIS = {"sigma": ((0, 0), (1, 1), (1, 0)), "tau": ((0, 0), (0, 1), (1, 1))}
NAME = {"sigma": "\\sigma", "tau": "\\tau"}


def boundary(t):
    out = Counter()
    for i in range(3):
        face = t[:i] + t[i + 1:]
        assert face in ARROWS, (t, i)
        out[ARROWS[face]] += (-1) ** i
    return out


D2 = {k: boundary(t) for k, t in TRIS.items()}


def delta1(phi):
    return {k: sum(phi.get(e, 0) * m for e, m in D2[k].items()) for k in TRIS}


assert delta1({"a": 1, "c": 1}) == {"sigma": 0, "tau": 0}
assert delta1({"b": 1}) == {"sigma": 1, "tau": 1} and delta1({"a": 1}) == {"sigma": -1, "tau": 1}
assert {k: delta1({"b": 1})[k] - delta1({"a": 1})[k] for k in TRIS} == {"sigma": 2, "tau": 0}


def hits(x0, name):
    """The number of points of the line x = x0 inside one copy of the open edge (the copies of an edge are glued)."""
    n = 0
    for (p, q), e in ARROWS.items():
        if e != name:
            continue
        p, q = np.array(p, float), np.array(q, float)
        if abs(q[0] - p[0]) > 1e-12:
            t = (x0 - p[0]) / (q[0] - p[0])
            if 0 < t < 1:
                n += 1
    copies = sum(1 for e in ARROWS.values() if e == name)
    return n / copies if name == "a" else n


assert hits(0.5, "a") == 1 and hits(0.5, "c") == 1 and hits(0.5, "b") == 0

ALT = ("Two copies of a square cut by its diagonal c into the triangles sigma, below the diagonal, and tau. The "
       "bottom and top edges are a, both pointing right, and the left and right edges are b, up on the left and "
       "down on the right. In the first square a coloured vertical line through the middle, labelled phi, crosses "
       "the bottom, the diagonal and the top. In the second square the triangle sigma is shaded darker and "
       "labelled sigma star; below it read: 2 sigma star equals delta b star minus delta a star.")


def square(c, dark=None):
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="accent", k=0.88)
    if dark:
        c.region(list(TRIS[dark]), color="accent", k=0.6)
    for (p, q), x in ARROWS.items():
        p, q = np.array(p, float), np.array(q, float)
        c.segment(p, q, width=0.7)
        c.arrow(p + 0.32 * (q - p), p + 0.44 * (q - p), width=0.9)
        m = (p + q) / 2
        if x == "c":
            c.label((0.3, 0.3), x, pos="above left", size="footnotesize")
        else:
            out = m - np.array([0.5, 0.5])
            c.label(m, x, pos=float(np.degrees(np.arctan2(out[1], out[0]))), size="footnotesize")
    for k, t in TRIS.items():
        ctr = sum(np.array(v, float) for v in t) / 3
        c.label(ctr + (np.array([0.08, -0.06]) if k == "sigma" else np.array([-0.08, 0.06])),
                NAME[k] + ("^*" if k == dark else ""), pos="center", size="footnotesize")
    for p in ((0, 0), (1, 0), (0, 1), (1, 1)):
        c.point(p, r=1.6)
    c.view(-0.55, 1.55, -0.45, 1.15)


@figure("g5-coh-klein", size=(FULL * 0.8, 1.95), panels=2, alt=ALT)
def plot(a, b):
    square(a)
    a.segment((0.5, 0), (0.5, 1), color="accent", width=1.4)
    a.arrow((0.5, 0.62), (0.5, 0.78), color="accent", width=1.0)
    for p in ((0.5, 0), (0.5, 0.5), (0.5, 1)):
        a.point(p, r=1.7, color="accent")
    a.label((0.5, 0.8), "\\varphi", pos="right", size="footnotesize", color="accent")
    a.label((0.5, -0.32), "\\varphi = a^* + c^*", pos="center", size="footnotesize")
    square(b, dark="sigma")
    b.label((0.5, -0.32), "2 \\sigma^* = \\delta b^* - \\delta a^*", pos="center", size="footnotesize")
