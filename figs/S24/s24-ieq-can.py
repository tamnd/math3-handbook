"""S24, Chapter 3, fig:ieq-can (05-ieq-optimize.md).

The surface area of a closed can of volume 1000 cubic centimetres against its radius r: S = 2 pi r^2 + 2000/r (solid),
the sum of the lids 2 pi r^2 and the side 2000/r (dashed). The least value is about 553.6 at r about 5.42, where the
two halves of the side, 1000/r each, equal the lids.
"""
import math

from mhb.figlib import WIDE, figure

S = lambda r: 2 * math.pi * r * r + 2000 / r
r0 = (1000 / (2 * math.pi)) ** (1 / 3)
assert abs(r0 - 5.419) < 1e-3 and abs(S(r0) - 553.6) < 0.1
assert abs(S(r0) - 3 * (2 * math.pi * 1000 ** 2) ** (1 / 3)) < 1e-9
assert all(S(r / 10) >= S(r0) for r in range(22, 111))

ALT = ("Axes with the radius r from 0 to 11 centimetres and the area from 0 to 1000 square centimetres. A dashed "
       "rising curve, the lids 2 pi r squared, and a dashed falling curve, the side 2000/r. The solid curve S, their "
       "sum, comes down from the top left, has its lowest point at about (5.42, 553.6), and rises again.")


@figure("s24-ieq-can", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def can(c):
    c.axes(0, 11.6, 0, 1060, xticks=[2, 4, 6, 8, 10], yticks=[200, 400, 600, 800, 1000], xlabel="r", ylabel="S")
    c.function(lambda r: 2 * math.pi * r * r, 0, 11, color="ink", dash="dashed", ymax=1050)
    c.function(lambda r: 2000 / r, 1.95, 11, color="ink", dash="dashed")
    c.function(S, 2.15, 11, n=300, ymax=1050)
    c.helper((r0, 0), (r0, S(r0)))
    c.point((r0, S(r0)), color="accent")
    c.label((r0, S(r0)), r"(5.42, 553.6)", pos="below right", size="footnotesize")
    c.label((8, 690), r"S", pos="above left", size="footnotesize")
    c.label((11, 760), r"2\pi r^2", pos="right", size="footnotesize")
    c.label((11, 182), r"\tfrac{2000}{r}", pos="above", size="footnotesize")
