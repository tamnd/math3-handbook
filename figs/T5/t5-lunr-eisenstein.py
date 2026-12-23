"""T5, Chapter 6, fig:lunr-eisenstein. The Newton polygon of x^5 + 2x^3 + 4x + 2 over Q_2, and the levels
of the powers of a root.

The program checks that the points between the ends are above the side, and that the five powers have five levels in [0, 1).
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

G = [2, 4, 0, 2, 0, 1]
N = 5


def order(n):
    k = 0
    while n % 2 == 0:
        n, k = n // 2, k + 1
    return k


POINTS = [(i, order(a)) for i, a in enumerate(G) if a]
assert POINTS == [(0, 1), (1, 2), (3, 1), (5, 0)]
SLOPE = Fraction(-1, N)
assert all(v > 1 + SLOPE * i for i, v in POINTS[1:-1])
LEVELS = [Fraction(j, N) for j in range(N + 1)]
assert len(set(LEVELS[:N])) == N and all(0 <= v < 1 for v in LEVELS[:N])
NAMES = ["1", r"\Pi", r"\Pi^2", r"\Pi^3", r"\Pi^4", r"\Pi^5"]
S = 7.6

ALT = ("Left, a plane with the points (0, 1), (1, 2), (3, 1) and (5, 0) and one segment from (0, 1) to (5, 0) "
       "with slope -1/5. The two points between are above it. Right, a line with the levels 0, 1/5, 2/5, 3/5, 4/5 "
       "and 1. The powers 1, Pi, Pi^2, Pi^3, Pi^4 are on the first five levels, and Pi^5 and pi = 2 are on the "
       "level 1.")


@figure("t5-lunr-eisenstein", size=(FULL, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.8, 13.6, -0.55, 2.95)
    c.axes(0, 5.7, 0, 2.6, xlabel="i", ylabel="v(a_i)", xticks=[1, 2, 3, 4, 5], yticks=[1, 2])
    c.segment((0, 1), (5, 0), color="accent", width=1.8)
    for i, p in enumerate(POINTS):
        c.point(p, color="accent" if i in (0, 3) else "ink", hollow=i in (1, 2), r=2.7)
    c.label((1.6, 0.62), r"-\frac15", pos="below left", size="footnotesize", color="accent")
    for j, v in enumerate(LEVELS):
        y = 2.4 * float(v)
        last = j == N
        c.segment((S, y), (S + 3.4, y), color="muted" if last else "accent", width=1.1, dash="dashed" if last else "solid")
        c.label((S - 0.1, y), str(v) if v in (0, 1) else rf"\frac{{{v.numerator}}}{{{v.denominator}}}", pos="left",
                size="scriptsize")
        c.label((S + 3.5, y), NAMES[j] + (r", \; \pi = 2" if last else ""), pos="right", size="footnotesize",
                color="muted" if last else "ink")
    c.label((S - 0.35, 2.78), "v", pos="center", size="footnotesize", color="muted", gap=0)
