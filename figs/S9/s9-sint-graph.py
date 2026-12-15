"""S9, Chapter 8, fig:sint-graph. 2000 at 5 % a year, simple interest, against the years. (a) The interest is 100 for
each year: its points lie on a line through 0. (b) The amount is 2000 and the interest: its points lie on a line that
starts at 2000, so the amount is not proportional to the time."""

from mhb.figlib import FULL, figure
from s9kit_sint import grid


@figure("s9-sint-graph", size=(FULL, 2.4), panels=2, share=False, alt="Left: the interest against years, points 0, 100, 200 up to 500 on a line through 0. Right: the amount against years, points from 2000 to 2500 on a line that starts at 2000.")
def graph(a, b):
    sx = 0.75
    grid(a, 5, 500, 100, sx, 0.006, xname="years", yname="interest")
    pts = [(t * sx, 100 * t * 0.006) for t in range(6)]
    a.path([pts[0], pts[-1]], color="accent", width=0.9)
    for p in pts:
        a.point(p, color="accent", r=2.2)
    a.caption = "the interest"
    grid(b, 5, 2500, 500, sx, 0.0012, xname="years", yname="amount")
    pts = [(t * sx, (2000 + 100 * t) * 0.0012) for t in range(6)]
    b.path([pts[0], pts[-1]], color="accent", width=0.9)
    for p in pts:
        b.point(p, color="accent", r=2.2)
    b.caption = "the amount"
