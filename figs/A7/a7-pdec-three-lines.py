"""A7, Chapter 4, fig:pdec-three-lines. The zero set of (xy, xz, yz) in R^3: the three coordinate axes.

A point lies in the zero set exactly when at most one coordinate is nonzero. The program checks this on a grid, and
that each axis is the zero set of one component of (x, y) meet (x, z) meet (y, z): the z-axis of (x, y), the y-axis
of (x, z) and the x-axis of (y, z).
"""

import itertools

from mhb.figlib import WIDE, figure, tint

GRID = list(itertools.product(range(-2, 3), repeat=3))
ZERO = {p for p in GRID if p[0] * p[1] == 0 and p[0] * p[2] == 0 and p[1] * p[2] == 0}
assert ZERO == {p for p in GRID if sum(1 for t in p if t) <= 1}
COMPS = {"(x, y)": (0, 1), "(x, z)": (0, 2), "(y, z)": (1, 2)}
AXIS = {name: {p for p in GRID if p[i] == 0 and p[j] == 0} for name, (i, j) in COMPS.items()}
assert set().union(*AXIS.values()) == ZERO
assert all(p[0] == p[1] == 0 for p in AXIS["(x, y)"])     # the z-axis

ALT = ("Three coordinate axes in space drawn thick, crossing at the origin. Each axis is labeled at its end with "
       "its component: x-axis (y, z), y-axis (x, z) and z-axis (x, y).")

COL = "accent"
L = 1.0


@figure("a7-pdec-three-lines", size=(WIDE * 0.55, 2.3), view=(30, 20), alt=ALT)
def three_lines(c):
    ends = {"(y, z)": (L, 0, 0), "(x, z)": (0, L, 0), "(x, y)": (0, 0, L)}
    where = {"(y, z)": "below", "(x, z)": "right", "(x, y)": "above"}
    for (name, e), axis in zip(ends.items(), "xyz"):
        c.path([tuple(-0.6 * t for t in e), e], color=COL, width=1.2)
        c.label(e, f"{axis}\\text{{-axis: }} {name}", pos=where[name], size="footnotesize")
    c.point((0, 0, 0), color="ink")
