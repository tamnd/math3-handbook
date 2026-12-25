"""C6, Chapter 7, fig:wvlt-cohen. A conjugate mirror filter whose translates overlap.

For the filter (1, 0, 0, 1)/sqrt 2 it is |m_0|^2 = cos(3w/2)^2, with zeros at pi/3 and pi. For Haar it is cos(w/2)^2.
The scaling function is phi = 1/3 on [0, 3). The program checks |m_0(w)|^2 + |m_0(w + pi)|^2 = 1, the equation of
refinement and the products 1/3, 2/9 and 1/9 of phi with its translates. The right panel
shows 3 phi, and the translate a little lower.
"""

import cmath
import math
from fractions import Fraction

from mhb.figlib import FULL, figure

PI = math.pi


def m2(taps, w):
    return abs(sum(h * cmath.exp(-1j * n * w) for n, h in enumerate(taps))) ** 2 / 4


LONG, HAAR = (1, 0, 0, 1), (1, 1)
for k in range(50):
    for h in (LONG, HAAR):
        assert abs(m2(h, k / 7) + m2(h, k / 7 + PI) - 1) < 1e-12
    assert abs(m2(LONG, k / 7) - math.cos(1.5 * k / 7) ** 2) < 1e-12
assert m2(LONG, PI / 3) < 1e-30


def phi(x):
    return Fraction(1, 3) if 0 <= x < 3 else 0


GRID = [Fraction(k, 2) + Fraction(1, 4) for k in range(-4, 16)]
assert all(phi(x) == phi(2 * x) + phi(2 * x - 3) for x in GRID)
assert [sum(phi(x) * phi(x - k) for x in GRID) / 2 for k in range(4)] == [Fraction(3 - k, 9) for k in range(4)]

ALT = ("Left: a solid curve with three humps of height 1 over [-pi, pi], with zeros at -pi/3, pi/3, -pi and pi. The "
       "dashed curve has one hump, with zeros at -pi and pi only. The interval from -pi/2 to pi/2 on the axis is "
       "thick. Right: two boxes of height 1/3, over [0, 3] and over [1, 4]. Their common part is shaded.")


@figure("c6-wvlt-cohen", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def cohen(a, b):
    a.axes(-PI, PI, 0, 1.1, xlabel=r"\omega", ylabel=r"|m_0|^2", yticks=[1], over=0.2, zero="",
           xticks=[-PI, -PI / 2, -PI / 3, PI / 3, PI / 2, PI], bare="y1",
           xticklabels=[r"-\pi", "", "", r"\frac\pi3", r"\frac\pi2", r"\pi"])
    a.segment((-PI / 2, 0), (PI / 2, 0), color="ink", width=2.2)
    a.function(lambda w: m2(HAAR, w), -PI, PI, color="ink", width=0.9, dash="dashed")
    a.function(lambda w: m2(LONG, w), -PI, PI, n=400, color="accent", width=1.2)
    b.axes(0, 4, 0, 1.1, xlabel="x", ylabel="", xticks=[1, 2, 3, 4], yticks=[1], yticklabels=[r"\frac13"], over=0.25)
    b.region([(1, 0), (3, 0), (3, 1), (1, 1)], k=0.8)
    b.path([(0, 0), (0, 1), (3, 1), (3, 0)], color="accent", width=1.2)
    b.path([(1, 0), (1, 0.97), (4, 0.97), (4, 0)], color="ink", width=1.2)
    b.label((0.5, 1), r"\varphi", pos="above", size="footnotesize", gap=3)
    b.label((3.6, 0.97), r"\varphi(\cdot - 1)", pos="above", size="footnotesize", gap=3)
