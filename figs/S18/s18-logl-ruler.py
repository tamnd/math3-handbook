"""S18, Chapter 8, fig:logl-ruler (01-logl-product.md).

A ruler with a logarithmic scale: the mark x at 10 log x cm from the mark 1 (2 at 3.01, 3 at 4.77, 6 at 7.78).
Braces show 10 log 2 + 10 log 3 = 10 log 6.
"""
import math

from mhb.figlib import FULL, figure

X = lambda v: 10 * math.log10(v)
assert round(X(2), 2) == 3.01 and round(X(3), 2) == 4.77 and abs(X(2) + X(3) - X(6)) < 1e-12
MINOR = [1 + k / 10 for k in range(1, 10)] + [2 + k / 2 for k in range(1, 16) if k % 2]


@figure("s18-logl-ruler", size=(FULL, 1.5), aspect="auto", alt="A ruler with marks 1 to 10 that crowd together to the right. Below it, a brace from 1 to 2, then a brace from 2 to 6 of the same length as the distance from 1 to 3; a long brace from 1 to 6 below them.")
def fig(c):
    c.polygon([(-0.3, 0), (10.3, 0), (10.3, 1), (-0.3, 1)], color="muted", width=0.5)
    for v in range(1, 11):
        c.segment((X(v), 1), (X(v), 0.55), width=0.6)
        c.label((X(v), 0.55), str(v), pos="below", size="scriptsize", gap=1)
    for v in MINOR:
        c.segment((X(v), 1), (X(v), 0.78), width=0.4)
    c.brace((X(2), -0.25), (0, -0.25), r"\log 2", size="scriptsize")
    c.brace((X(6), -0.25), (X(2), -0.25), r"\log 3", size="scriptsize")
    c.brace((X(6), -1.05), (0, -1.05), r"\log 6", size="scriptsize")
    c.text((10.2, -0.6), "1 unit = 10 cm", pos="left", size="scriptsize", color="muted")
