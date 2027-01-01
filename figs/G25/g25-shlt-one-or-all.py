"""G25, Chapter 7, fig:shlt-one-or-all. The two cases of the one-or-all axiom P2.

Left: the point p is collinear with exactly one point x of the line L. Right: p is collinear with all points of L, and
the lines from p to L fill a plane, drawn as a light triangle. The program checks with exact fractions that the marked
points lie on L.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

L0, L1 = (F(0), F(0)), (F(6), F(0))          # the ends of the drawn part of L
P = (F(3), F(3))                             # the point p
X = (F(3), F(0))                             # the point x of the left panel
MARKS = [(F(k, 2), F(0)) for k in (1, 3, 6, 9, 11)]   # some points of L in the right panel


def on_line(q):
    """q lies on the line through L0 and L1."""
    return (L1[0] - L0[0]) * (q[1] - L0[1]) == (L1[1] - L0[1]) * (q[0] - L0[0])


assert on_line(X) and all(on_line(q) for q in MARKS)


def f(p):
    return (float(p[0]), float(p[1]))


ALT = ("Two panels, each with a horizontal line L and a point p above it. Left: one segment joins p to the point x of L, "
       "and no other point of L is joined to p. Right: segments join p to several points of L, and together with L they "
       "bound a shaded triangle, a plane of lines through p.")


@figure("g25-shlt-one-or-all", size=(FULL * 0.8, 1.9), panels=2, alt=ALT)
def plot(a, b):
    for c in (a, b):
        c.segment(f(L0), f(L1), width=1.2)
        c.label(f(L1), "L", pos="right")
    a.segment(f(P), f(X), color="accent", width=1.1)
    a.point(f(X), "x", pos="below", r=2.0)
    a.point(f(P), "p", pos="above", r=2.0, color="accent")
    b.region([f(P), f(L0), f(L1)], color="accent")
    for q in MARKS:
        b.segment(f(P), f(q), color="accent", width=1.0)
        b.point(f(q), r=1.6)
    b.point(f(P), "p", pos="above", r=2.0, color="accent")
