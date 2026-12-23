"""N20, Chapter 8, fig:curr-multiplicity. The circle under the cube map, and the projection of an S-shaped curve.

(a) The curve has the angle 3 t and a radius near 1, for t in [0, 2 pi]; the program checks the winding number 3. (b) The curve is
(x(s), s) with a cubic x; the program checks the sum of the signs of x' over the points above each value.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = np.linspace(0, 2 * math.pi, 361)
R = 1 + 0.13 * np.cos(T)
Z = R * np.exp(3j * T)
wind = np.unwrap(np.angle(Z))
assert round((wind[-1] - wind[0]) / (2 * math.pi)) == 3
S = np.linspace(-1.36, 1.36, 273)


def X(s):
    return 1.5 * s**3 - 1.5 * s


xs = X(S)
lo, hi = X(1 / math.sqrt(3)), X(-1 / math.sqrt(3))
for c in np.linspace(xs[0] + 0.01, xs[-1] - 0.01, 56):
    signs = [np.sign(b - a) for a, b in zip(xs, xs[1:]) if (a - c) * (b - c) < 0]
    if min(abs(c - lo), abs(c - hi)) > 0.02:
        assert sum(signs) == 1 and len(signs) == (3 if lo < c < hi else 1)
ALT = ("Two panels. (a) A closed curve winds three times around near the unit circle, with arrows in the same direction. (b) An "
       "S-shaped curve above a horizontal line. Dashed lines go down from its two turning points. The parts of the line outside "
       "carry the number one, and the middle part carries one minus one plus one.")


@figure("n20-curr-multiplicity", size=(FULL * 0.95, 2.35), panels=2, share=False, ratios=[1, 1.35], alt=ALT)
def draw(one, two):
    one.circle((0, 0), 1, color="muted", width=0.6, dash="dashed")
    one.path([(z.real, z.imag) for z in Z], closed=True, color="series1", width=1.2)
    for k in (30, 150, 270):
        one.arrow((Z[k].real, Z[k].imag), (Z[k + 2].real, Z[k + 2].imag), color="series1", width=1.2)
    one.label((0, 0), r"3\,[\![S]\!]", pos="center", color="series1")
    y0 = -1.05
    H = 0.42
    two.path([(x, H * s) for x, s in zip(xs, S)], color="series1", width=1.4)
    for k in (40, 137, 235):
        two.arrow((xs[k], H * S[k]), (xs[k + 2], H * S[k + 2]), color="series1", width=1.4)
    two.segment((xs[0], y0), (xs[-1], y0), color="series2", width=1.6)
    two.helper((hi, -H / math.sqrt(3)), (hi, y0))
    two.helper((lo, H / math.sqrt(3)), (lo, y0))
    two.helper((xs[0], H * S[0]), (xs[0], y0))
    two.helper((xs[-1], H * S[-1]), (xs[-1], y0))
    two.label(((xs[0] + lo) / 2, y0), "1", pos="below", color="series2", gap=4)
    two.label((0, y0), "1-1+1", pos="below", color="series2", gap=4)
    two.label(((xs[-1] + hi) / 2, y0), "1", pos="below", color="series2", gap=4)
