"""S9, Chapter 8, fig:sint-compare. 1000 at 10 % a year for 10 years. Simple interest: the points lie on a line, from
1000 to 2000. Compound interest: each point is 1.1 times the one before, so the points bend up, to about 2594."""

from mhb.figlib import FULL, figure
from s9kit_sint import grid


@figure("s9-sint-compare", size=(FULL, 2.6), alt="A graph of the amount against years 0 to 10. The simple points lie on a straight line from 1000 to 2000. The compound points start at the same place and bend upward to about 2600.")
def compare(c):
    sx, sy = 0.75, 0.0011
    grid(c, 10, 3000, 500, sx, sy, xname="years", yname="amount")
    simple = [(t * sx, (1000 + 100 * t) * sy) for t in range(11)]
    comp = [(t * sx, 1000 * 1.1 ** t * sy) for t in range(11)]
    assert round(1000 * 1.1 ** 10) == 2594
    c.path([simple[0], simple[-1]], color="muted", width=0.8)
    c.path(comp, color="accent", width=0.9)
    for p in simple:
        c.point(p, color="ink", r=2.0)
    for p in comp:
        c.point(p, color="accent", r=2.2)
    c.text((10 * sx + 0.2, 2000 * sy), "simple", pos="right", size="small")
    c.text((10 * sx + 0.2, 2594 * sy), "compound", pos="right", size="small", color="accent")
