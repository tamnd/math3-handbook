"""N9, Chapter 6, fig:pwv-opening. A string plucked at x = 1/4, at the times 0, 1/8, 1/4 and 1/2.

The shape is u = (G(x + t) + G(x - t))/2 with the odd extension G of the start with the period 2 (prop:pwv-reflection).
The program computes u in exact fractions, draws only its corner points, and checks that u is linear between them. It
checks the values of ex:pwv-plucked at x = 1/4 and the slope 4/3 of the middle piece.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure


def g(x):
    x = x % 2
    return -g(2 - x) if x > 1 else min(4 * x, F(4, 3) * (1 - x))


def u(x, t):
    return (g(x + t) + g(x - t)) / 2


TIMES = (F(0), F(1, 8), F(1, 4), F(1, 2))


def corners(t):
    marks = {F(0), F(1)}
    for k in range(-2, 4):
        marks |= {s + d * t for s in (F(1, 4) + 2 * k, -F(1, 4) + 2 * k) for d in (1, -1)}
    return sorted(x for x in marks if 0 <= x <= 1)


for t in TIMES:
    xs = corners(t)
    assert all(u((a + b) / 2, t) == (u(a, t) + u(b, t)) / 2 for a, b in zip(xs, xs[1:]))
assert [u(F(1, 4), t) for t in TIMES] == [1, F(2, 3), F(1, 3), -F(1, 3)]
assert (u(F(3, 8), F(1, 8)) - u(F(1, 8), F(1, 8))) / F(1, 4) == F(4, 3)

ALT = ("Four small panels with the string from 0 to 1. At time 0 it is a triangle with the top 1 at x = 1/4. At time "
       "1/8 the top is replaced by a gentler straight piece between x = 1/8 and x = 3/8. At time 1/4 this piece begins "
       "at the left end and ends at x = 1/2. At time 1/2 the string goes down from 0 to -1/3 at x = 1/4 and then up "
       "to 1/3 at x = 3/4, and down to 0 at the right end.")


@figure("n9-pwv-opening", size=(FULL * 0.95, 1.5), panels=4, share=False, aspect="auto", alt=ALT)
def draw(*panels):
    names = ("$t = 0$", r"$t = \frac18$", r"$t = \frac14$", r"$t = \frac12$")
    for c, t, name in zip(panels, TIMES, names):
        c.axes(0, 1, -0.45, 1.1, xlabel="", ylabel="", xticks=[1], yticks=[1], over=0.06, zero="")
        if t:
            c.path([(float(x), float(u(x, F(0)))) for x in corners(F(0))], color="muted", width=0.5, dash="dashed")
        pts = [(float(x), float(u(x, t))) for x in corners(t)]
        c.path(pts, color="series1", width=1.4)
        c.caption = name
