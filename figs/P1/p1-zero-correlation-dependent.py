"""P1, Chapter 7, fig:jd-zero-correlation-dependent. Uncorrelated variables that depend on each other.

Panel (a): X uniform on {-1, 0, 1} and Y = X^2, the three points of the joint pmf, each with the probability 1/3;
Cov(X, Y) = E[X^3] - E[X] E[X^2] = 0. Panel (b): X uniform on [-1, 1] and Y = X^2, 200 simulated pairs on the
parabola, with the dashed line y = E[Y] = 1/3. The program checks the exact covariances and that the sample
covariance of the 200 pairs is small.
"""

import random
from fractions import Fraction

from mhb.figlib import FULL, figure, style, tint

XS = [-1, 0, 1]
EX = sum(Fraction(x, 3) for x in XS)
EY = sum(Fraction(x * x, 3) for x in XS)
EXY = sum(Fraction(x ** 3, 3) for x in XS)
assert EX == 0 and EXY - EX * EY == 0

rng = random.Random(3)
PTS = []
for _ in range(200):
    x = 2 * rng.random() - 1
    PTS.append((x, x * x))
mx = sum(x for x, _ in PTS) / 200
my = sum(y for _, y in PTS) / 200
cov = sum((x - mx) * (y - my) for x, y in PTS) / 200
assert abs(cov) < 0.03 and abs(my - 1 / 3) < 0.05

ALT = ("Two panels. (a) Three dots at (-1, 1), (0, 0) and (1, 1), each marked one third. (b) 200 dots on the "
       "parabola y = x squared over -1 to 1, with a dashed horizontal line at height one third.")


@figure("p1-zero-correlation-dependent", size=(FULL, 2.0), panels=2, alt=ALT)
def zero(a, b):
    for c in (a, b):
        c.axes(-1.25, 1.25, -0.1, 1.2, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[1], zero="")
    for x in XS:
        a.point((x, x * x), r=2.2, color="accent")
        a.label((x, x * x), r"\tfrac13", pos="above right" if x >= 0 else "above left", size="footnotesize")
    a.caption = r"$X \in \{-1, 0, 1\}$, $Y = X^2$"
    b.function(lambda x: x * x, -1, 1, color=tint("muted", 0.5), width=style.GRID)
    for p in PTS:
        b.point(p, r=0.8, color="accent")
    b.segment((-1.1, 1 / 3), (1.1, 1 / 3), color="ink", width=style.VECTOR, dash="dashed")
    b.label((1.1, 1 / 3), r"\tfrac13", pos="right", size="footnotesize")
    b.caption = r"$X$ uniform on $[-1, 1]$, $Y = X^2$"
