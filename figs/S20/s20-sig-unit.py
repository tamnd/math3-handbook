"""S20, Chapter 6, fig:sig-unit (05-sig-telescoping.md).

A segment from 0 to 1, drawn 8 long. The pieces 1/(k(k+1)) = 1/k - 1/(k+1) for k = 1..5 lie one after the other,
light and dark in turn, and end at 1 - 1/6 = 5/6. A brace marks the gap 1/6 to the point 1.
"""
from fractions import Fraction as F

from mhb.figlib import FULL, figure

L = 8.0
pieces = [F(1, k * (k + 1)) for k in range(1, 6)]
ends = [sum(pieces[:i + 1]) for i in range(5)]
assert ends == [1 - F(1, k + 1) for k in range(1, 6)] and ends[-1] == F(5, 6) and 1 - ends[-1] == F(1, 6)
NAMES = [r"\frac12", r"\frac16", r"\frac1{12}", "", ""]


@figure("s20-sig-unit", size=(FULL * 0.9, 1.5), alt="A long segment from 0 to 1. Five pieces lie on it one after the other, with the lengths one half, one sixth, one twelfth, one twentieth and one thirtieth, so they get shorter. They end at five sixths. A brace marks the gap of one sixth from five sixths to 1.")
def unit(c):
    start = F(0)
    for i, p in enumerate(pieces):
        x0, x1 = float(start) * L, float(start + p) * L
        c.region([(x0, 0), (x1, 0), (x1, 0.4), (x0, 0.4)], color="accent", k=0.45 if i % 2 == 0 else 0.85,
                 edge="ink", width=0.5)
        if NAMES[i]:
            c.label(((x0 + x1) / 2, 0.4), NAMES[i], pos="above", size="footnotesize")
        start += p
    c.segment((0, 0), (L, 0), color="ink")
    for x, t in ((0, "0"), (L * 5 / 6, r"\frac56"), (L, "1")):
        c.tick((x, 0), (0, 1), length=4.0)
        c.label((x, 0), t, pos="below", size="footnotesize")
    c.brace((L * 5 / 6, 0.5), (L, 0.5), r"\frac16", size="footnotesize")
