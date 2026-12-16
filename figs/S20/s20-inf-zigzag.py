"""S20, Chapter 10, fig:inf-zigzag (04-inf-no-sum.md).

The partial sums 1, 0, 1, 0, ... of 1 - 1 + 1 - ... for n = 1 to 12, and the band from 0 to 1 of width 1 around S =
1/2, that is the tolerance 1/2. The dots lie on the edges of the band, not inside, since |S_n - 1/2| = 1/2.
"""
from fractions import Fraction as F

from mhb.figlib import FULL, figure

pts = [(n, 1 if n % 2 else 0) for n in range(1, 13)]
assert all(abs(F(v) - F(1, 2)) == F(1, 2) for _, v in pts)
SY = 1.6


@figure("s20-inf-zigzag", size=(FULL * 0.8, 1.7), aspect="auto", alt="Dots of the partial sums 1, 0, 1, 0 for n from 1 to 12, joined by a thin zigzag line. A shaded band from 0 to 1 around a dashed line at one half. All the dots lie on the top and bottom edges of the band, none inside.")
def zigzag(c):
    c.region([(0, 0), (12.6, 0), (12.6, SY), (0, SY)], color="muted", k=0.85)
    c.axes(0, 12.6, 0, 1.25 * SY, xlabel="n", ylabel=r"S_n", xticks=[1, 5, 10], yticks=[SY / 2, SY],
           yticklabels=[r"\frac12", "1"])
    c.segment((0, SY / 2), (12.6, SY / 2), color="muted", dash="dashed")
    c.polyline([(n, v * SY) for n, v in pts], color="muted", width=0.5)
    c.points([(n, v * SY) for n, v in pts], color="accent", r=2.0)
