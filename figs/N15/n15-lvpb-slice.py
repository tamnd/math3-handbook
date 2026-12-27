"""N15, Chapter 6, fig:lvpb-slice. The slice of a Hartogs figure, and a line near a boundary point.

The program checks the set on the left with random points, and on the right that the segment from v to p leaves the
set at q.
"""

import numpy as np

from mhb.figlib import WIDE, figure

A, B = 0.4, 0.6
SHAPE = [(0, 0), (A, 0), (A, B), (1, B), (1, 1), (0, 1)]
rng = np.random.default_rng(6)
q = rng.random((400, 2))
inside = (q[:, 0] < A) | (q[:, 1] > B)
assert np.allclose(np.mean(inside), 1 - (1 - A) * B, atol=0.06)
V, BB, P, R = -1.0, 0.1, 1.0, 2.2


def line(x):
    return 0.1 + 0.1 * x


def top(x):
    return line(x) + 0.9 * (x - BB) * (x - P) / (1 + 0.5 * (x - 0.5) ** 2)


s = np.linspace(V, P, 401)
assert np.all(top(s[s < BB - 1e-9]) > line(s[s < BB - 1e-9])) and np.isclose(top(BB), line(BB))
dent = s[(s > BB + 1e-9) & (s < P - 1e-9)]
assert np.isclose(top(P), line(P)) and np.all(top(dent) < line(dent))
assert np.hypot(P - V, line(P) - line(V)) < R

ALT = ("Two pictures. Left: axes |z| and |w|. An L-shaped region H is filled: the part left of a and the part above b. "
       "A thick segment on the horizontal axis goes from 0 to a hollow dot at a. Right: a filled region Omega under a "
       "curve that has a dent. A dashed circle B has its center at the point p on the curve. A thin line goes "
       "through a point v in Omega and through p. It leaves Omega at q, before p.")


@figure("n15-lvpb-slice", size=(WIDE * 1.1, 2.4), panels=2, alt=ALT)
def slices(a, b):
    k = 4.0
    a.view(-0.7, 4.95, -0.75, 4.75)
    a.region([(k * x, k * y) for x, y in SHAPE], k=0.8, edge="accent", width=0.8)
    a.axes(0, k * 1.03, 0, k * 1.03, xlabel=r"\lvert z \rvert", ylabel=r"\lvert w \rvert", xticks=(), yticks=(),
           zero="", over=0.15)
    a.segment((0, 0), (k * A, 0), color="ink", width=2.6)
    a.point((k * A, 0), hollow=True, r=2.4)
    a.label((k * A, 0), "a", pos="below", size="footnotesize", gap=4)
    a.label((k, 0), "1", pos="below", size="footnotesize", gap=4)
    a.label((0, k), "1", pos="left", size="footnotesize")
    a.label((0, k * B), "b", pos="left", size="footnotesize")
    a.label((k * 0.2, k * 0.8), "H", pos="center", color="accent")
    b.view(-1.65, 3.55, -2.3, 2.6)
    x = np.linspace(-1.5, 3.3, 140)
    b.region([(-1.5, -2.2), *zip(x, top(x)), (3.3, -2.2)], k=0.84)
    b.path(np.column_stack([x, top(x)]), color="accent", width=1.0)
    b.circle((P, line(P)), R, color="muted", width=0.8, dash="dashed")
    b.segment((-1.5, line(-1.5)), (3.3, line(3.3)), color="muted", width=0.5)
    b.segment((V, line(V)), (BB, line(BB)), color="ink", width=1.8)
    b.point((V, line(V)), "v", pos="below", size="footnotesize", r=2)
    b.point((P, line(P)), r=2)
    b.label((P, line(P)), "p", pos="above", size="footnotesize", gap=5)
    b.point((BB, line(BB)), hollow=True, r=2.2)
    b.label((BB, line(BB)), "q", pos="above right", size="footnotesize", gap=4)
    b.label((0.9, -1.45), r"\Omega", pos="center", color="accent")
    u = np.radians(58)
    b.label((P + R * np.cos(u), line(P) + R * np.sin(u)), "B", pos="above right", size="footnotesize", gap=2)
    a.caption, b.caption = "the slice of $H$", "a line near $p$"
