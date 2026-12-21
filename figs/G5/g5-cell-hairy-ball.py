"""G5, Chapter 8, fig:cell-hairy-ball. A tangent field on S^2 with one zero, of index 2.

(a) The field v(w) = -w^2 in the chart w near the north pole N, drawn on a grid of step 0.4 in the square
[-1.2, 1.2]^2 without the origin. Each arrow points along v(w); its length grows with |v(w)| up to a cap, so the arrows
near N are short. N is a dot at the origin. (b) The circle |w| = 1 round N with the unit directions of v at twelve
equally spaced points, drawn from the points of the circle. The program checks that the direction of v turns twice
along the circle: the sum of the angle steps over 2 pi is 2.
"""

import numpy as np

from mhb.figlib import FULL, figure


def v(w):
    return -w * w


T = np.linspace(0, 2 * np.pi, 721)
ANGLES = np.unwrap(np.angle(v(np.exp(1j * T))))
assert round((ANGLES[-1] - ANGLES[0]) / (2 * np.pi)) == 2

STEPS = 0.4 * np.arange(-3, 4)
GRID = [complex(x, y) for x in STEPS for y in STEPS if abs(complex(x, y)) > 1e-9]
assert len(GRID) == 48

ALT = ("Two pictures. Left: a square grid of small arrows of a vector field in the plane, with a dot N at the "
       "centre where the field is zero; the arrows near N are short. Right: a circle round N with twelve unit arrows "
       "attached to it; as the circle is run once, the arrows turn round twice.")


@figure("g5-cell-hairy-ball", size=(FULL * 0.8, 1.8), panels=2, alt=ALT)
def plot(a, b):
    for w in GRID:
        z = v(w)
        L = 0.08 + 0.22 * min(abs(z) / 1.0, 1.0)
        d = z / abs(z) * L
        p = np.array([w.real, w.imag]) - 0.5 * np.array([d.real, d.imag])
        a.arrow(p, p + np.array([d.real, d.imag]), color="accent", width=0.8)
    a.point((0, 0), "N", pos="below right", r=2.2)
    a.view(-1.45, 1.45, -1.45, 1.45)

    b.circle((0, 0), 1.0, color="muted", width=0.7)
    for k in range(12):
        w = np.exp(2j * np.pi * k / 12)
        d = v(w) / abs(v(w)) * 0.32
        p = np.array([w.real, w.imag])
        b.point(p, r=1.4)
        b.arrow(p, p + np.array([d.real, d.imag]), color="accent", width=1.0)
    b.point((0, 0), "N", pos="below right", r=2.2)
    b.view(-1.45, 1.45, -1.45, 1.45)
