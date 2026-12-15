"""F2, Chapter 6, fig:fnd-exchange. The structure with two elements a and b in which R is equality: each element has
an arrow to itself and none to the other. There (forall y)(exists x) R(x, y) is true and (exists x)(forall y) R(x, y)
is false, so the converse of the exchange law is not valid.

The program checks both truth values on the structure before it draws.
"""

import math

from mhb.figlib import FULL, figure

U = ["a", "b"]
R = {(u, u) for u in U}
assert all(any((x, y) in R for x in U) for y in U)
assert not any(all((x, y) in R for y in U) for x in U)

ALT = ("Two points labelled a and b inside a rounded box marked A. Each point has a loop arrow from itself back to "
       "itself, and there is no arrow between the two points: R is equality. To the right, two lines: for all y there "
       "is an x with R of x and y, true; there is an x with R of x and y for all y, false.")

H_IN = 1.45


def loop(c, p):
    cx, cy, r = p[0], p[1] + 0.42, 0.3
    pts = [(cx + r * math.cos(math.radians(t)), cy + r * math.sin(math.radians(t))) for t in range(-60, 241, 10)]
    c.path(pts, color="accent", width=0.8, arrow="->")


@figure("f2-fnd-exchange", size=(FULL, H_IN), alt=ALT)
def exchange(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, yp = 3.4, H / 2 - 0.45
    for i, u in enumerate(U):
        p = (x0 + 1.8 * i, yp)
        c.point(p, u, pos="below", r=3.0)
        loop(c, p)
    c.rounded_rect(x0 - 0.8, yp - 0.85, x0 + 2.6, yp + 1.15, 0.25, color="muted", width=0.5)
    c.label((x0 + 2.75, yp + 1.0), r"\mathfrak{A}", pos="right", size="small")
    xt = x0 + 4.2
    c.label((xt, H / 2 + 0.45), r"\forall y \, \exists x \, R(x, y)\text{: true}", pos="right", size="small", gap=0)
    c.label((xt, H / 2 - 0.45), r"\exists x \, \forall y \, R(x, y)\text{: false}", pos="right", size="small", gap=0,
            color="accent")
