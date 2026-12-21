"""G1, Chapter 7, fig:ury-tietze-1d. A function on a closed set of the line and its extension.

A = {0} u {1/n : n >= 1} u [1.5, 2.5], a closed set. On A, f(0) = 0, f(1/n) = (-1)^n / n and
f(x) = 0.8 sin(pi (x - 1.5)) on [1.5, 2.5]; f is continuous on A since f(1/n) -> 0 = f(0). The extension F is
linear on each bounded gap of A and constant on the two unbounded gaps. The program checks that F = f at the points
of A that it draws, that |F| <= 1, and that on the gap (1/(n+1), 1/n) the values of F lie between those at its
ends, so that |F| <= 1/n on [0, 1/n] and F is continuous at 0.
"""

import math

from mhb.figlib import FULL, figure

NMAX = 40
PTS = sorted([(0.0, 0.0)] + [(1 / n, (-1) ** n / n) for n in range(1, NMAX + 1)])


def f_int(x):
    return 0.8 * math.sin(math.pi * (x - 1.5))


KNOTS = PTS + [(1.5, f_int(1.5))]
EXT = [(-0.4, 0.0)] + KNOTS + [(1.5 + k / 100, f_int(1.5 + k / 100)) for k in range(1, 101)] + [(3.0, f_int(2.5))]


def F(x):
    for (x0, y0), (x1, y1) in zip(EXT, EXT[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0) if x1 > x0 else y0
    raise ValueError(x)


assert all(abs(F(x) - y) < 1e-12 for x, y in PTS)
assert all(abs(F(1.5 + k / 100) - f_int(1.5 + k / 100)) < 1e-12 for k in range(101))
assert all(abs(F(-0.4 + 3.4 * k / 3000)) <= 1 for k in range(3001))
for n in range(1, NMAX):
    a, b = 1 / (n + 1), 1 / n
    vals = [F(a + (b - a) * k / 50) for k in range(51)]
    assert min(vals) >= min(F(a), F(b)) - 1e-12 and max(vals) <= max(F(a), F(b)) + 1e-12
    assert max(abs(v) for v in vals) <= 1 / n + 1e-12
ALT = ("A graph over the line from -0.4 to 3. Dots mark the values of f at the points 1/n, alternately above and below "
       "the axis and closer to 0 as n grows, and at 0. A thick arc is f on the interval from 1.5 to 2.5. A thin "
       "coloured line joins the dots in a zigzag that shrinks toward 0, rises from the dot at 1 to the arc, and is "
       "flat to the left of 0 and to the right of 2.5.")


@figure("g1-ury-tietze-1d", size=(FULL * 0.82, 1.7), alt=ALT)
def tietze1d(c):
    c.axes(-0.4, 3.0, -1.1, 1.0, xlabel="x", ylabel="", xticks=(1, 1.5, 2, 2.5), yticks=(-1, 1), halo=True)
    c.curve(EXT, color="accent", width=0.8)
    c.curve([(1.5 + k / 100, f_int(1.5 + k / 100)) for k in range(101)], color="ink", width=1.8)
    for x, y in PTS:
        if x == 0 or x > 1 / 13:
            c.point((x, y), r=1.6)
    c.label((1.0, -1.0), "f(1) = -1", pos="right", size="scriptsize")
    c.label((2.0, 0.8), "f", pos="above", size="footnotesize")
    c.label((2.75, f_int(2.5)), "F", pos="above", size="footnotesize", color="accent")
