"""A7, Chapter 11, fig:rlr-edim. A line, a node and a cusp at the origin with dimension and embedding dimension.

The embedding dimension is 2 minus the rank of the linear part at the origin. The program computes the linear parts
from the coefficients, and checks that the drawn points lie on the curves.
"""

from mhb.figlib import WIDE, figure

# polynomials as {(i, j): coefficient of x^i y^j}
LINE = {(0, 1): 1}
NODE = {(0, 2): 1, (2, 0): -1, (3, 0): -1}
CUSP = {(0, 2): 1, (3, 0): -1}
edim = lambda f: 2 - (1 if f.get((1, 0), 0) or f.get((0, 1), 0) else 0)
assert [edim(f) for f in (LINE, NODE, CUSP)] == [1, 2, 2]
value = lambda f, x, y: sum(a * x ** i * y ** j for (i, j), a in f.items())

R = [-1.3 + 2.6 * k / 140 for k in range(141)]
PTS = {"line": [(-1.0, 0.0), (1.0, 0.0)],
       "node": [(t * t - 1, t ** 3 - t) for t in R],
       "cusp": [(t * t, t ** 3) for t in (0.75 * r for r in R)]}
for key, f in (("line", LINE), ("node", NODE), ("cusp", CUSP)):
    assert all(abs(value(f, *p)) < 1e-9 for p in PTS[key])

ALT = ("Three panels with the origin marked. Left, a straight line, with dim 1 and edim 1. Middle, a curve with a loop "
       "that crosses itself at the origin, with dim 1 and edim 2. Right, a curve with a sharp corner at the origin, with "
       "dim 1 and edim 2.")


@figure("a7-rlr-edim", size=(WIDE * 0.95, 1.9), panels=3, alt=ALT)
def edim_panels(*panels):
    for c, key, eq, f in zip(panels, ("line", "node", "cusp"), ("y = 0", "y^2 = x^2 + x^3", "y^2 = x^3"),
                             (LINE, NODE, CUSP)):
        c.view(-1.2, 1.2, -1.95, 1.0)
        c.path(PTS[key], color="accent", width=1.3)
        c.point((0, 0), color="ink")
        c.label((0, -1.3), eq, pos="center", size="footnotesize")
        c.label((0, -1.72), rf"\dim = 1, \ \operatorname{{edim}} = {edim(f)}", pos="center", size="footnotesize")
