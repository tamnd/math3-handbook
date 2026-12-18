"""N6, Chapter 9, fig:radn-opening. A density that changes sign and its distribution function.

The density f(x) = pi cos(pi x) + 1/2 on [0, 3] is positive on [0, x0], [2 - x0, 2 + x0] and negative on (x0, 2 - x0),
(2 + x0, 3], where x0 = arccos(-1/(2 pi)) / pi, about 0.551. Left: f, with the parts where f > 0 shaded in the accent
and the parts where f < 0 shaded grey. Right: F(x) = sin(pi x) + x/2, the value of nu on [0, x],
with dashed lines at the three zeros of f.

The program checks the zeros of f and checks F against a midpoint sum of f.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return math.pi * math.cos(math.pi * x) + 0.5


def F(x):
    return math.sin(math.pi * x) + x / 2


a = math.acos(-1 / (2 * math.pi)) / math.pi
zeros = [a, 2 - a, 2 + a]
assert abs(a - 0.551) < 1e-3
assert all(abs(f(z)) < 1e-12 for z in zeros)
for x in (0.4, 1.3, 3.0):
    n = 20000
    s = sum(f((i + 0.5) * x / n) for i in range(n)) * x / n
    assert abs(s - F(x)) < 1e-6, (x, s)

ALT = ("Two panels. Left: a wave that starts at about 3.6, falls below zero near x = 0.55, rises above zero near "
       "x = 1.45 and falls below again near x = 2.55, on the interval from 0 to 3. The parts above the axis are "
       "shaded dark and the parts below are shaded grey. Right: the curve sin(pi x) + x/2, which rises to about 1.26, "
       "falls to about -0.26, rises to about 2.26 and ends at 1.5.")


def pieces(lo, hi, k=120):
    xs = [lo + (hi - lo) * i / k for i in range(k + 1)]
    return [(lo, 0)] + [(x, f(x)) for x in xs] + [(hi, 0)]


@figure("n6-radn-opening", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def opening(p, q):
    p.axes(0, 3.15, -2.9, 3.9, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[-2, 2], over=0.15)
    cuts = [0] + zeros + [3]
    for lo, hi in zip(cuts, cuts[1:]):
        p.region(pieces(lo, hi), color="accent" if f((lo + hi) / 2) > 0 else "muted", k=0.8)
    p.function(f, 0, 3, n=300, color="accent", width=1.1)
    p.label((0.25, 3.3), "f", pos="right", size="small")
    p.caption = r"the density $f$"
    q.axes(0, 3.15, -0.6, 2.5, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[1, 2], over=0.15)
    for z in zeros:
        q.helper((z, 0), (z, F(z)))
        q.point((z, F(z)), r=1.4)
    q.function(F, 0, 3, n=300, color="accent", width=1.1)
    q.label((3, 1.5), "F", pos="right", size="small")
    q.caption = r"$F(x) = \nu([0, x])$"
