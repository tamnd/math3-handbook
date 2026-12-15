"""S17, Chapter 7, fig:pdiv-steps (01-pdiv-long.md).

The coefficients of the running remainder in the long division of 2x^3 + 3x^2 - x + 5 by x + 2, drawn as bars over
the powers x^3, x^2, x, 1. Each step makes the leading coefficient zero, so the degree falls by one, and the division
stops at the remainder 3.
"""
from mhb.figlib import FULL, figure

P = [2, 3, -1, 5]     # x^3, x^2, x, 1
D = [1, 2]            # x + 2


def steps(p, d):
    r = list(p)
    out = [list(r)]
    q = []
    for i in range(len(p) - len(d) + 1):
        m = r[i] / d[0]
        q.append(m)
        for j, c in enumerate(d):
            r[i + j] -= m * c
        out.append(list(r))
    return q, out


Q, ROWS = steps(P, D)
assert Q == [2, -1, 1] and ROWS == [[2, 3, -1, 5], [0, -1, -1, 5], [0, 0, 1, 5], [0, 0, 0, 3]]
for x in range(-4, 5):
    assert 2 * x**3 + 3 * x**2 - x + 5 == (x + 2) * (2 * x * x - x + 1) + 3

NAMES = ["x^3", "x^2", "x", "1"]
CAPS = ["start", "after step 1", "after step 2", "after step 3"]


@figure("s17-pdiv-steps", size=(FULL, 1.9), panels=4, aspect="auto", alt="Four small bar charts over the powers x cubed, x squared, x and 1. The first shows the coefficients 2, 3, minus 1 and 5. In each next chart the leftmost bar that is not zero has become zero: first minus 1, minus 1, 5 remain, then 1 and 5, and at the end only the number 3 remains.")
def bars(*cv):
    for c, row, cap in zip(cv, ROWS, CAPS):
        lead = next(i for i, v in enumerate(row) if v != 0)
        c.segment((-0.5, 0), (3.5, 0), width=0.5)
        for i, v in enumerate(row):
            x0, x1 = i - 0.32, i + 0.32
            col = "accent" if i == lead else "muted"
            if v != 0:
                c.region([(x0, 0), (x1, 0), (x1, v), (x0, v)], color=col, edge=col)
                c.label((i, v), f"{v:g}", pos="above" if v > 0 else "below", size="footnotesize")
            c.label((i, -2.7), NAMES[i], pos="center", size="footnotesize", color="muted")
        c.segment((-0.5, 5.9), (-0.49, 5.9), color="white")
        c.caption = cap
