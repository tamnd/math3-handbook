"""A7, Chapter 7, fig:kpit-converse. Choosing generators one at a time for p = (x, y, z) in k[x, y, z].

Over R the zero set of x is the plane x = 0, the zero set of (x, y) is the z-axis and the zero set of (x, y, z) is
the origin. Each new element avoids the minimal prime of the ideal before it: y is not in (x), and z is not in (x, y).
The program checks the three zero sets on sample points and the two avoidance conditions on monomials.
"""

import numpy as np

from mhb.figlib import WIDE, figure


def zeros(gens, p):
    return all(abs(g(*p)) < 1e-12 for g in gens)


X, Y, Z = (lambda x, y, z: x), (lambda x, y, z: y), (lambda x, y, z: z)
for t in np.linspace(-1, 1, 5):
    for s in np.linspace(-1, 1, 5):
        assert zeros([X], (0, t, s))
        assert zeros([X, Y], (0, 0, t)) and (zeros([X, Y], (0, t, s)) == (abs(t) < 1e-12))
assert zeros([X, Y, Z], (0, 0, 0)) and not zeros([X, Y, Z], (0, 0, 0.5))
# y is not in (x) and z is not in (x, y): a monomial lies in a monomial prime iff it has one of its variables
assert "y" not in {"x"} and "z" not in {"x", "y"}

ALT = ("Three panels with the same axes. The first shows the vertical plane x = 0, the second the z-axis drawn "
       "thick, the third a dot at the origin.")

L = 1.1


def axes(c):
    c.axes3(length=(1.4, 1.4, 1.3), labels=("x", "y", "z"))


@figure("a7-kpit-converse", size=(WIDE, 2.0), panels=3, view=(-55, 22), alt=ALT)
def converse(left, mid, right):
    left.polygon3([(0, -L, -L * 0.8), (0, L, -L * 0.8), (0, L, L * 0.8), (0, -L, L * 0.8)], fill="accent", k=0.75,
                  opacity=0.5, edge="accent")
    axes(left)
    left.label((0, L, L * 0.8), "V(x)", pos="above right", size="footnotesize")
    axes(mid)
    mid.segment3((0, 0, -L * 0.8), (0, 0, L * 0.8), color="accent", width=1.8)
    mid.label((0, 0, L * 0.8), "V(x, y)", pos="left", size="footnotesize")
    axes(right)
    right.point((0, 0, 0), color="accent", r=2.4)
    right.label((0, 0, 0), "V(x, y, z)", pos="below left", size="footnotesize", gap=4)
