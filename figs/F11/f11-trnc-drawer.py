"""F11, Chapter 7, fig:trnc-drawer. A type of six socks in three pairs, with its 0-truncation and its (-1)-truncation.

In the middle is the type A: six points in three rows, one row for each pair, and two different arcs between the two
socks of a pair. On the left, ||A||_0 has one point for each pair. On the right, ||A||_{-1} has one point. An arrow
goes from the left sock of each pair to its point |a|_0, and from the right sock of each pair to the point |a|_{-1}.
The program checks the counts (six socks, three pairs, two arcs for each pair, three and one points), that the two arcs
of a pair meet only at the socks, that no two arrows cross, and that every label keeps clear of every line.
"""

import numpy as np

from f11trnc import arc, clear, dist, shorten, spot
from mhb.figlib import figure

W, H = 4.4, 2.0
YS = [1.6, 1.05, 0.5]
XL, XA, XB, XR = 0.55, 1.85, 2.45, 3.85
SOCKS = [(np.array([XA, y]), np.array([XB, y])) for y in YS]
ARCS = [(arc(a, b, 0.13), arc(a, b, -0.13)) for a, b in SOCKS]
ZERO = [np.array([XL, y]) for y in YS]
ONE = np.array([XR, YS[1]])
TO0 = [shorten(a, z, 0.09) for (a, _), z in zip(SOCKS, ZERO)]
TO1 = [shorten(b, ONE, 0.09) for _, b in SOCKS]
assert sum(len(s) for s in SOCKS) == 6 and len(ARCS) == 3 and len(ZERO) == 3
for (a, b), (u, d) in zip(SOCKS, ARCS):
    assert np.allclose(u[0], a) and np.allclose(u[-1], b) and np.allclose(d[0], a) and np.allclose(d[-1], b)
    assert min(dist(p, d) for p in u[3:-3]) > 0.02


def cross(p, q, r, s):
    """True when the open segments pq and rs cross."""
    def o(a, b, c):
        return np.sign((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))
    return o(p, q, r) * o(p, q, s) < 0 and o(r, s, p) * o(r, s, q) < 0


ARROWS = TO0 + TO1
assert not any(cross(*ARROWS[i], *ARROWS[j]) for i in range(6) for j in range(i + 1, 6))
LINES = [ln for pair in ARCS for ln in pair] + [np.array(s) for s in ARROWS]
LAB_A = spot(SOCKS[0][0], "above", (0.04, 0.045), 0.07) + (-0.09, 0)
LAB_Z = spot(ZERO[0], "above", (0.12, 0.055), 0.06)
LAB_O = spot(ONE, "right", (0.17, 0.055), 0.06)
TITLES = [(np.array([XL, 0.15]), r"\lVert A \rVert_0"), (np.array([(XA + XB) / 2, 0.15]), r"A"),
          (np.array([XR, 0.15]), r"\lVert A \rVert_{-1}")]
for q, half in ((LAB_A, (0.04, 0.045)), (LAB_Z, (0.12, 0.055)), (LAB_O, (0.17, 0.055))):
    assert clear(q, half, LINES)
for q, _ in TITLES:
    assert clear(q, (0.2, 0.06), LINES)
ALT = ("In the middle, the type A: six dots in three rows, two socks of a pair in each row, joined by two arcs, one "
       "above and one below. On the left, three dots, the type of pairs, with an arrow from the left sock of each row to "
       "its dot; the top dot is labeled bars a zero. On the right, one dot, labeled bars a minus one, with an arrow from "
       "the right sock of each row. The top left sock is labeled a.")


@figure("f11-trnc-drawer", size=(W, H), alt=ALT)
def drawer(c):
    c.view(0, W, 0, H)
    for u, d in ARCS:
        c.curve(u, color="series1", width=0.9)
        c.curve(d, color="series2", width=0.9)
    for p, q in TO0:
        c.arrow(p, q, color="muted", width=0.6)
    for p, q in TO1:
        c.arrow(p, q, color="muted", width=0.6)
    for a, b in SOCKS:
        c.point(a, r=2.0)
        c.point(b, r=2.0)
    for z in ZERO:
        c.point(z, r=2.2)
    c.point(ONE, r=2.2)
    c.label(LAB_A, r"a", pos="center", size="scriptsize")
    c.label(LAB_Z, r"\lvert a \rvert_0", pos="center", size="scriptsize")
    c.label(LAB_O, r"\lvert a \rvert_{-1}", pos="center", size="scriptsize")
    for q, t in TITLES:
        c.label(q, t, pos="center", size="footnotesize")
