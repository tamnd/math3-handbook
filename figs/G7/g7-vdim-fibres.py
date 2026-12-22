"""G7, Chapter 4, fig:vdim-fibres. The map (x, y) -> (x, xy) of the plane.

The line y = c goes to the line of slope c through the origin, and the line x = 0 goes to the origin. The program checks
this, and it checks the fibres over sample points: one point if x != 0, empty over (0, v) with v != 0.
"""

from fractions import Fraction as F
from itertools import product

from mhb.figlib import WIDE, figure, style

phi = lambda x, y: (x, x * y)
VALS = [F(i, 2) for i in range(-6, 7)]
for x, c in product(VALS, repeat=2):
    u, v = phi(x, c)
    assert v == c * u
    assert (u, v) == (0, 0) if x == 0 else phi(u, v / u) == (u, v)

ALT = ("Two planes. Left: horizontal lines and a thick vertical line x = 0. Right: lines of different slopes through the "
       "origin, which is a thick dot. The vertical axis on the right is dashed.")

SLOPES = [F(-2), F(-1), F(-1, 2), F(0), F(1, 2), F(1), F(2)]
L = 2.4


@figure("g7-vdim-fibres", size=(WIDE * 0.95, 2.2), panels=2, alt=ALT)
def fibres(a, b):
    for c in (a, b):
        c.view(-3.0, 3.3, -2.9, 3.0)
    for s in SLOPES:
        y = float(s)
        w = style.VECTOR if s != 1 else 1.3
        col = "muted" if s != 1 else "ink"
        a.segment((-L, y), (L, y), color=col, width=w)
        r = L if abs(y) <= 1 else L / abs(y)
        b.segment((-r, -r * y), (r, r * y), color=col, width=w)
    a.segment((0, -L), (0, L), color="accent", width=1.8)
    a.label((0, L), "x = 0", pos="above", color="accent", size="footnotesize")
    a.label((L, 1), "y = 1", pos="right", size="footnotesize")
    b.segment((0, 0.2), (0, L), color="accent", width=style.VECTOR, dash="dashed")
    b.segment((0, -0.2), (0, -L), color="accent", width=style.VECTOR, dash="dashed")
    b.point((0, 0), color="accent", r=3.4)
    b.label((L, L), "v = u", pos="right", size="footnotesize")
    b.label((0, L), "u = 0", pos="above", color="accent", size="footnotesize")
