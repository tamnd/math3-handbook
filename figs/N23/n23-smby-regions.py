"""N23, Chapter 3, fig:smby-regions. The points z where three methods sum the geometric series.

Convergence: |z| < 1. The means (E, q) multiply by (q + z)/(q + 1), so they sum the series for |z + q| < q + 1; here q = 2.
Borel: Re z < 1. The program checks that the first disc is in the second one, that the second one is in the half-plane,
and that (E, 2) sums the series at z = -4.5 with the value 1/(1 - z).
"""

import cmath
import math

from mhb.figlib import FULL, figure

for _i in range(360):
    _u = cmath.exp(1j * math.pi * _i / 180)
    assert abs(_u + 2) <= 3 + 1e-12 and (-2 + 3 * _u).real <= 1 + 1e-12

# (E, 2) at z = -4.5: the means of s_k = (1 - z^(k+1))/(1 - z) are (1 - z((2 + z)/3)^n)/(1 - z)
_z = -4.5
_direct = sum(math.comb(20, k) * 2 ** (20 - k) * (1 - _z ** (k + 1)) / (1 - _z) for k in range(21)) / 3**20
assert abs(_direct - (1 - _z * ((2 + _z) / 3) ** 20) / (1 - _z)) < 1e-6
assert abs((2 + _z) / 3) < 1

ALT = ("Two circles in the plane touch from the inside at the point 1: a small dark disc with center 0 and radius 1, and a "
       "large light disc with center -2 and radius 3. A vertical line through the point 1 touches both. The region to the "
       "left of the line has a very light shade.")


@figure("n23-smby-regions", size=(FULL * 0.78, 2.6), alt=ALT)
def regions(c):
    c.region([(-8, -3.25), (1, -3.25), (1, 3.25), (-8, 3.25)], color="series3", k=0.92, edge=None, width=0)
    c.region([(-2 + 3 * math.cos(math.radians(t)), 3 * math.sin(math.radians(t))) for t in range(0, 360, 2)],
             color="series1", k=0.72, edge="series1", width=0.9)
    c.region([(math.cos(math.radians(t)), math.sin(math.radians(t))) for t in range(0, 360, 3)], color="series1", k=0.35,
             edge="series1", width=0.9)
    c.axes(-8, 3.0, -3.25, 3.25, xlabel=r"\operatorname{Re} z", ylabel=r"\operatorname{Im} z", xticks=[-5, -2],
           yticks=(), over=0.35, zero="", bare=("x-5",))
    c.label((-5, 0), "-5", pos="below left", size="footnotesize", gap=3)
    c.segment((1, -3.25), (1, 3.25), color="series3", width=1.1)
    c.point((1, 0), "1", pos="below right", r=2.2, size="footnotesize")
    c.label((-3.6, 1.2), r"(E, 2)", pos="center", size="footnotesize", color="series1")
    c.text((-6.6, 2.4), "Borel", pos="center", size="footnotesize", color="series3")
