"""F12, Chapter 7, fig:rena-casus. Left: the graph of t^3 - 3t + 1, with p = -3, q = 1 and D = (q/2)^2 + (p/3)^3 =
-3/4, and its three real roots 2 cos(2 pi/9), 2 cos(4 pi/9) and 2 cos(8 pi/9). Right: the plane of (p, q), with the
region 4p^3 + 27q^2 < 0 shaded, that is |q| < 2(-p/3)^(3/2), where the cubic has three distinct real roots, and the
point (-3, 1). The program checks the roots, D, the discriminant 81 and that (-3, 1) lies in the region."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

P, Q = -3.0, 1.0
D = (Q / 2) ** 2 + (P / 3) ** 3
assert math.isclose(D, -0.75)
ROOTS = sorted(2 * math.cos(2 * math.pi * k / 9) for k in (1, 2, 4))


def f(t):
    return t ** 3 + P * t + Q


for r in ROOTS:
    assert abs(f(r)) < 1e-12
assert [round(r, 10) for r in ROOTS] == [-1.8793852416, 0.3472963553, 1.5320888862]
r1, r2, r3 = ROOTS
assert math.isclose(((r1 - r2) * (r1 - r3) * (r2 - r3)) ** 2, 81.0) and math.isclose(-4 * P ** 3 - 27 * Q ** 2, 81)
assert 4 * P ** 3 + 27 * Q ** 2 < 0

P0, P1, Q0, Q1 = -4.6, 1.5, -3.5, 3.5


def bound(p):
    """The boundary of the region: q = 2(-p/3)^(3/2) for p <= 0."""
    return 2 * (-p / 3) ** 1.5


# The region is cut off at |q| = Q1 - 0.2; the bound reaches it before p = P0.
QC = Q1 - 0.2
PC = -3 * (QC / 2) ** (2 / 3)
assert P0 < PC < 0 and math.isclose(bound(PC), QC)
ps = np.linspace(PC, 0.0, 120)
REGION = ([(PC, QC), (P0, QC), (P0, -QC), (PC, -QC)] + [(p, -bound(p)) for p in ps] +
          [(p, bound(p)) for p in ps[::-1]])
assert abs(Q) < bound(P)

ALT = ("Two panels. Left: the graph of t cubed minus 3t plus 1 for t from about -2.3 to 2.1. It rises, falls and "
       "rises again, and it crosses the t axis three times, near -1.88, 0.35 and 1.53, where three dots sit. Right: "
       "the p q plane. A shaded region lies to the left of the q axis, between the two branches of the curve q equal "
       "to plus or minus 2 times (-p/3) to the power 3/2, which meet in a cusp at the origin. A dot marks the point "
       "(-3, 1) inside the region.")


@figure("f12-rena-casus", size=(5.3, 2.5), panels=2, aspect="auto", share=False, alt=ALT)
def draw(c1, c2):
    c1.axes(-2.4, 2.2, -4.0, 4.0, xlabel="t", ylabel="", xticks=[-2, -1, 1, 2], yticks=[-4, -2, 2, 4],
             zero="")
    c1.function(f, -2.3, 2.1, color="series1", width=style.CURVE)
    for r, pos in zip(ROOTS, ("below right", "below left", "above left")):
        c1.point((r, 0.0), f"{r:.2f}", pos=pos, size="footnotesize", halo=True)
    c1.label((-1.0, 3.6), "t^3 - 3t + 1", pos="center", size="footnotesize", color="series1")

    c2.region(REGION, color="series2", k=0.8)
    c2.axes(P0, P1, Q0, Q1, xlabel="p", ylabel="q", xticks=[-4, -3, -2, -1, 1], yticks=[-3, -2, -1, 1, 2, 3])
    c2.function(bound, PC, 0.0, color="series2", width=style.CURVE)
    c2.function(lambda p: -bound(p), PC, 0.0, color="series2", width=style.CURVE)
    c2.point((P, Q), "(-3, 1)", pos="above", size="footnotesize")
    c2.text((-3.4, -1.2), "three real roots", pos="center", size="footnotesize")
    c2.text((0.15, -2.6), "one real root", pos="right", size="footnotesize")
