"""C4, Chapter 2, fig:cvxf-subdifferential. The subdifferential of f(x) = max(x1 + x2, x1 - x2, -2 x1) at 0.

(a) The level sets f = c for c = 1/2, 1, 3/2 are the triangles with the corners (c, 0), (-c/2, 3c/2) and (-c/2, -3c/2),
where two of the three planes meet; the dashed rays from 0 are the creases where two pieces are equal. (b) At the
origin all three pieces are active, and the subdifferential is the convex hull of their gradients (1, 1), (1, -1)
and (-2, 0), a triangle. It contains 0 = (1/3)(1, 1) + (1/3)(1, -1) + (1/3)(-2, 0), so 0 is the minimizer. The
program checks the corners of the level sets and the weights in exact arithmetic."""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

GRADS = [(1, 1), (1, -1), (-2, 0)]


def f(x):
    return max(g[0] * x[0] + g[1] * x[1] for g in GRADS)


def tri(c):
    return [(c, 0), (-c / 2, 3 * c / 2), (-c / 2, -3 * c / 2)]


for c in (Fr(1, 2), Fr(1), Fr(3, 2)):
    for v in tri(c):
        assert f(v) == c and sorted(g[0] * v[0] + g[1] * v[1] for g in GRADS)[1] == c   # two pieces active
W = [Fr(1, 3)] * 3
assert sum(W) == 1 and all(sum(w * g[i] for w, g in zip(W, GRADS)) == 0 for i in range(2))

ALT = ("Two panels. (a) Three nested triangles around the origin, each with one corner on the positive horizontal "
       "axis and two corners on the left; dashed rays go from the origin through the corners. (b) A tinted triangle "
       "with the corners (1, 1), (1, -1) and (-2, 0), with the origin inside it.")


@figure("c4-cvxf-subdifferential", size=(FULL, 2.3), panels=2, alt=ALT)
def subdifferential(a, b):
    a.view(-1.6, 2.0, -2.5, 2.5)
    a.segment((-1.4, 0), (1.9, 0), color="muted", width=0.4)
    a.segment((0, -2.4), (0, 2.4), color="muted", width=0.4)
    for v in tri(1.6):
        a.segment((0, 0), v, color="muted", width=0.5, dash="dashed")
    for c in (0.5, 1.0, 1.5):
        a.polygon(tri(c), color="accent", width=1.0 if c == 1.5 else 0.7)
    a.point((0, 0), color="ink", r=1.4)
    a.label((1.5, 0), "f = 3/2", pos="below right", size="footnotesize", color="accent")
    a.caption = "level sets of $f$"
    b.view(-2.5, 1.9, -1.6, 1.6)
    b.segment((-2.4, 0), (1.7, 0), color="muted", width=0.4)
    b.segment((0, -1.5), (0, 1.5), color="muted", width=0.4)
    b.region(GRADS, color="accent", edge="accent", width=1.0)
    b.point((1, 1), label="(1, 1)", pos="right")
    b.point((1, -1), label="(1, -1)", pos="right")
    b.point((-2, 0), label="(-2, 0)", pos="above")
    b.point((0, 0), label="0", pos="above left", color="ink")
    b.caption = r"$\partial f(0)$"
