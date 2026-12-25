"""N9, Chapter 8, fig:pne-influence. Two solutions of the wave equation whose data agree for |x| <= 1.

Both start at rest, with g(x) = exp(-8 x^2) and with g + 0.7 b, where b is a bump on 1 < x < 2. By the formula of
d'Alembert u = (g(x+t) + g(x-t))/2. The program checks that the solutions agree for |x| <= 1 - t and differ close to the
right end of this interval outside it.
"""

import math

from mhb.figlib import FULL, figure


def g(x):
    return math.exp(-8 * x * x)


def bump(x):
    return (1 - 4 * (x - 1.5) ** 2) ** 3 if 1 < x < 2 else 0.0


def first(x, t):
    return (g(x + t) + g(x - t)) / 2


def second(x, t):
    return first(x, t) + 0.35 * (bump(x + t) + bump(x - t))


TIMES = (0, 0.4, 0.8)
for t in TIMES:
    r = 1 - t
    assert all(first(r * j / 200, t) == second(r * j / 200, t) for j in range(-200, 200))
    assert second(r + 0.1, t) - first(r + 0.1, t) > 0.01

ALT = ("Three panels for t = 0, 0.4 and 0.8. Each has two curves and a shaded strip around x = 0 with the half width "
       "1, 0.6 and 0.2. In the strip the two curves are the same. Right of the strip the second curve has an "
       "additional hump, which reaches exactly to the strip; for t = 0.4 and 0.8 it has split into two humps, and "
       "the left one reaches to the strip.")


@figure("n9-pne-influence", size=(FULL * 0.97, 1.6), panels=3, share=False, aspect="auto", alt=ALT)
def influence(*panels):
    for c, t in zip(panels, TIMES):
        r = 1 - t
        c.region([(-r, 0), (r, 0), (r, 1.05), (-r, 1.05)], color="series1")
        c.axes(-1.6, 2.9, 0, 1.05, xlabel="x", ylabel="", xticks=[-1, 1, 2], yticks=[1], over=0.1, bare=("y1",))
        c.function(lambda x, t=t: second(x, t), -1.6, 2.9, n=500, color="series2", width=1.2)
        c.function(lambda x, t=t: first(x, t), -1.6, 2.9, n=500, color="ink", width=0.7)
        c.caption = f"$t = {t}$"
