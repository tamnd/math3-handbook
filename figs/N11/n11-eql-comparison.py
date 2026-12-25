"""N11, Chapter 11, fig:eql-comparison. Two ordered films over a ring, and a touching from below that cannot happen.

In (a) both curves are profiles of films. In (b) the lower curve is not a film. It is the upper one minus a function
with a double zero.
"""

import math

from mhb.figlib import FULL, figure


def film(c, r):
    return c * (math.acosh(2 / c) - math.acosh(r / c))


def bad(r):
    return film(0.95, r) - 0.9 * (r - 1.45) ** 2 * (2 - r) - 0.55 * (r - 1.45) ** 2 * (r < 1.45)


R = [1 + i / 100 for i in range(101)]
assert all(film(0.6, r) <= film(0.95, r) for r in R)
assert all(bad(r) <= film(0.95, r) + 1e-12 for r in R) and abs(bad(1.45) - film(0.95, 1.45)) < 1e-12

ALT = ("Two pictures of curves over the interval from 1 to 2. All curves fall to the same point at the right end. "
       "(a) The curve v is above the curve u. (b) The curve u is below v and touches it at one inner point, where "
       "both have the same tangent.")


@figure("n11-eql-comparison", size=(FULL * 0.95, 2.0), panels=2, aspect="auto", alt=ALT)
def draw(one, two):
    for c, f in ((one, lambda r: film(0.6, r)), (two, bad)):
        c.axes(0.85, 2.05, 0, 1.12, xlabel="r", ylabel="", xticks=[1, 2], yticks=(), origin=(0.85, 0),
               zero="", over=0.06)
        for x in (1, 2):
            c.segment((x, 0), (x, 1.05), color="muted", width=0.5, dash="dotted")
        c.path([(r, film(0.95, r)) for r in R], color="ink", width=1.4)
        c.path([(r, f(r)) for r in R], color="accent", width=1.4)
        c.label((1.12, film(0.95, 1.12)), "v", pos="above right")
        c.label((1.12, f(1.12)), "u", pos="below left", color="accent")
        c.point((2, 0), color="ink", r=2)
    t = 1.45
    s = -0.95 / math.sqrt(t * t - 0.95 ** 2)
    y = film(0.95, t)
    two.segment((t - 0.3, y - 0.3 * s), (t + 0.3, y + 0.3 * s), color="muted", width=0.7, dash="dashed")
    two.point((t, y), color="ink", r=2)
