"""S14, Chapter 2, fig:slp-rise-run. From P = (1, 2) to Q = (5, 4): the run is 4, the rise is 2, and the slope is
2 / 4 = 1/2."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s14 import dot, plane, slope_triangle


@figure("s14-slp-rise-run", size=(FULL * 0.55, 2.0), alt="A coordinate plane from 0 to 6 across and 0 to 5 up. The points P = (1, 2) and Q = (5, 4) are joined by a segment. A tinted right triangle under the segment has a horizontal leg labelled run = 4 and a vertical leg labelled rise = 2.")
def rise_run(c):
    P = plane(c, 0, 6, 0, 5, ux=0.38)
    p, q = (1, 2), (5, 4)
    s = slope_triangle(c, P, p, q, run=r"\text{run} = 4", rise=r"\text{rise} = 2")
    assert s == Fraction(1, 2)
    c.path([P(p), P(q)], color="accent", width=1.3)
    dot(c, P, p, label="P", pos="above left")
    dot(c, P, q, label="Q", pos="above left")
