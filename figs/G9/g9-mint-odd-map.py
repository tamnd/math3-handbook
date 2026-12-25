"""G9, Chapter 3, fig:mint-odd-map. The cube on the circle, counted on the upper half circle.

(a) The points of the upper half circle with z^3 = i or z^3 = -i, at 30, 90 and 150 degrees, and the opposite of the point at
90 degrees. (b) phi(theta) = cos(3 theta), the real part of z^3, on the half circle. The program checks the values of z^3 and the
three simple zeros.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

VALUE = {30: 1j, 90: -1j, 150: 1j, 270: 1j}
for deg, w in VALUE.items():
    assert abs(cmath.exp(1j * math.radians(deg)) ** 3 - w) < 1e-12
TH = np.linspace(0, math.pi, 181)
PHI = np.cos(3 * TH)
assert np.allclose(PHI, (np.exp(1j * TH) ** 3).real) and np.isclose(PHI[0], -PHI[-1])
ROOTS = [math.pi / 6, math.pi / 2, 5 * math.pi / 6]
assert np.allclose(np.cos(np.multiply(3, ROOTS)), 0) and np.allclose(np.abs(np.sin(np.multiply(3, ROOTS))), 1)
assert np.count_nonzero(np.diff(np.sign(np.cos(3 * np.linspace(0.001, math.pi - 0.001, 1000))))) == 3

ALT = ("Two panels. On the left, a circle whose upper half is drawn thick, with dots at 30, 90 and 150 degrees and a hollow dot "
       "at 270 degrees, joined to the dot at 90 degrees by a dashed line. On the right, a wave over the interval from 0 to pi "
       "that starts at 1, ends at -1 and has three marked zeros.")


@figure("g9-mint-odd-map", size=(FULL * 0.9, 2.0), panels=2, share=False, ratios=(1.0, 1.5), alt=ALT)
def odd_map(a, b):
    a.view(-1.6, 1.6, -1.5, 1.45)
    spot = lambda deg: (math.cos(math.radians(deg)), math.sin(math.radians(deg)))
    a.circle((0, 0), 1.0, color="muted", width=0.7)
    a.arc((0, 0), 1.0, 0, 180, color="series1", width=1.6)
    a.helper(spot(90), spot(270))
    for deg, where in ((30, "right"), (90, "above"), (150, "left"), (270, "below")):
        a.point(spot(deg), color="series2", r=2.2, hollow=deg == 270)
        a.label(spot(deg), "i" if VALUE[deg] == 1j else "-i", pos=where, color="series2", gap=4.5)
    a.label((0, -0.05), "z^3", pos="center", color="series2", halo=True)
    k = 1.25
    b.view(-0.45, math.pi + 0.35, -1.5 * k, 1.5 * k)
    b.path([(-0.15, 0), (math.pi + 0.3, 0)], color="muted", width=0.6, arrow="->")
    b.path([(0, -1.3 * k), (0, 1.4 * k)], color="muted", width=0.6, arrow="->")
    b.curve(list(zip(TH, k * PHI)), color="series1", width=1.6)
    for y in (-1, 1):
        b.tick((0, k * y), direction=(1, 0))
        b.label((0, k * y), str(y), pos="left", size="footnotesize", gap=4)
    for x in ROOTS:
        b.point((x, 0), color="series2", r=2.2)
    b.segment((math.pi, 0), (math.pi, -k), color="muted", width=0.4, dash="dashed")
    b.label((math.pi, 0), r"\pi", pos="above", size="footnotesize", gap=4)
    b.label((0.75 * math.pi, 0.75 * k), r"\varphi(\theta)", pos="right", color="series1", gap=5)
