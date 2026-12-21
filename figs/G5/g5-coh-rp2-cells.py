"""G5, Chapter 9, fig:coh-rp2-cells. Cochains on the Delta complex of the projective plane.

The square of fig:shom-rp2-delta: the edge a runs along the bottom to the right and along the top to the left, b runs up the left side and down the right
side, and the diagonal c runs from (0, 0) to (1, 1). The triangles are sigma = [(0,0), (1,1), (1,0)] and
tau = [(0,0), (1,1), (0,1)], so d sigma = b - a + c and d tau = a - b + c. Panel (a) marks the edge c and the
triangle sigma, with the integral coboundaries d c* = sigma* + tau* and d(c* - a*) = 2 sigma*. Panel (b) marks the
edges a and c of the cocycle a* + c* mod 2, with its value 1 on the cycle c. The program computes the coboundaries
from the faces of the triangles, checks these formulas over Z and mod 2, and checks that a* + c* is not a coboundary
mod 2 (the coboundaries of degree 1 are 0 and a* + b*).
"""

from collections import Counter

import numpy as np

from mhb.figlib import FULL, figure

ARROWS = {((0, 0), (1, 0)): "a", ((1, 1), (0, 1)): "a", ((0, 0), (0, 1)): "b", ((1, 1), (1, 0)): "b",
          ((0, 0), (1, 1)): "c"}
TRIS = {"sigma": ((0, 0), (1, 1), (1, 0)), "tau": ((0, 0), (1, 1), (0, 1))}
NAME = {"sigma": "\\sigma", "tau": "\\tau"}


def boundary(t):
    out = Counter()
    for i in range(3):
        face = t[:i] + t[i + 1:]
        assert face in ARROWS, (t, i)
        out[ARROWS[face]] += (-1) ** i
    return out


D2 = {k: boundary(t) for k, t in TRIS.items()}


def delta1(phi, mod=0):
    """The coboundary of a 1-cochain phi (a dict on a, b, c): its values on sigma and tau."""
    out = {k: sum(phi.get(e, 0) * m for e, m in D2[k].items()) for k in TRIS}
    return {k: v % mod for k, v in out.items()} if mod else out


assert delta1({"c": 1}) == {"sigma": 1, "tau": 1}
assert delta1({"c": 1, "a": -1}) == {"sigma": 2, "tau": 0}
assert delta1({"a": 1, "c": 1}, 2) == {"sigma": 0, "tau": 0}
# d v* = -(a* + b*) and d w* = a* + b*, since a and b run from v to w and c is a loop at v
cobound = {(0, 0, 0), (1, 1, 0)}
assert (1, 0, 1) not in cobound

ALT = ("Two copies of a square cut by its diagonal c into the triangles sigma, below the diagonal, and tau. The "
       "bottom and top edges are a, the left and right edges are b, with arrows as in the projective plane. In the "
       "first square the diagonal c is coloured and sigma is shaded darker; below it read: delta c star equals "
       "sigma star plus tau star, and delta of c star minus a star equals 2 sigma star. In the second square the "
       "edges a and c are coloured; below it read: delta of a star plus c star is 0 mod 2, and its value on c is 1.")


def square(c, marked, dark=None):
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="accent", k=0.88)
    if dark:
        c.region(list(TRIS[dark]), color="accent", k=0.6)
    for (p, q), x in ARROWS.items():
        p, q = np.array(p, float), np.array(q, float)
        on = x in marked
        col = "accent" if on else "ink"
        c.segment(p, q, color=col, width=1.4 if on else 0.7)
        c.arrow(p + 0.42 * (q - p), p + 0.58 * (q - p), color=col, width=0.9)
        m = (p + q) / 2
        if x == "c":
            c.label((0.68, 0.72), x + ("^*" if on else ""), pos="above left", size="footnotesize", color=col)
        else:
            out = m - np.array([0.5, 0.5])
            c.label(m, x + ("^*" if on else ""), pos=float(np.degrees(np.arctan2(out[1], out[0]))),
                    size="footnotesize", color=col)
    for k, t in TRIS.items():
        ctr = sum(np.array(v, float) for v in t) / 3
        c.label(ctr + (np.array([0.06, -0.04]) if k == "sigma" else np.array([-0.06, 0.04])), NAME[k],
                pos="center", size="footnotesize")
    for p in ((0, 0), (1, 1)):
        c.point(p, r=1.6)
    for p in ((1, 0), (0, 1)):
        c.point(p, r=1.6, hollow=True)
    c.view(-0.55, 1.55, -0.7, 1.15)


@figure("g5-coh-rp2-cells", size=(FULL * 0.8, 2.0), panels=2, alt=ALT)
def plot(a, b):
    square(a, {"c"}, dark="sigma")
    a.label((0.5, -0.3), "\\delta c^* = \\sigma^* + \\tau^*", pos="center", size="footnotesize")
    a.label((0.5, -0.55), "\\delta (c^* - a^*) = 2 \\sigma^*", pos="center", size="footnotesize")
    square(b, {"a", "c"})
    b.label((0.5, -0.3), "\\delta (a^* + c^*) = 0 \\ \\text{in} \\ \\mathbb{Z}/2", pos="center", size="footnotesize")
    b.label((0.5, -0.55), "(a^* + c^*)(c) = 1", pos="center", size="footnotesize")
