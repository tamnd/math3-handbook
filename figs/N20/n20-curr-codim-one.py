"""N20, Chapter 8, fig:curr-codim-one. A curve with the winding numbers 1 and 2, and its two layers.

The curve is r = 1 + 2 cos t. The program computes the winding numbers at two points, and checks that the lengths of the outer and the
inner loop add up to the length of the curve.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

T = np.linspace(0, 2 * math.pi, 601)
Z = (1 + 2 * np.cos(T)) * np.exp(1j * T)


def winding(p):
    a = np.unwrap(np.angle(Z - p))
    return round((a[-1] - a[0]) / (2 * math.pi))


assert winding(0.5) == 2 and winding(2) == 1 and winding(-1) == 0
INNER = Z[200:401]
OUTER = np.concatenate([Z[400:-1], Z[:201]])
assert abs(INNER[0]) < 1e-9 and abs(OUTER[0]) < 1e-9
total = np.abs(np.diff(Z)).sum()
assert np.isclose(np.abs(np.diff(INNER)).sum() + np.abs(np.diff(OUTER)).sum(), total)
ALT = ("Two panels. (a) A closed curve with a small loop inside a large one, with arrows counterclockwise. The number one is written "
       "between the loops and the number two in the small loop. (b) The two loops apart: the region of the large loop, with the name "
       "E one, and the region of the small loop, with the name E two.")


def xy(z, dx=0.0):
    return [(w.real + dx, w.imag) for w in z]


@figure("n20-curr-codim-one", size=(FULL * 0.95, 2.3), panels=2, share=True, ratios=[1, 1.35], alt=ALT)
def draw(one, two):
    one.region(xy(OUTER), color="series1", k=0.85)
    one.region(xy(INNER), color="series1", k=0.6)
    one.path(xy(Z), closed=True, color="series1", width=1.4)
    for k in (90, 298, 510):
        one.arrow(*xy(Z[[k, k + 2]]), color="series1", width=1.4)
    one.label((0.52, 0), "2", pos="center")
    one.label((1.9, 0), "1", pos="center")
    two.region(xy(OUTER), color="series1", k=0.85)
    two.path(xy(OUTER), closed=True, color="series1", width=1.4)
    two.region(xy(INNER, 3.5), color="series2", k=0.75)
    two.path(xy(INNER, 3.5), closed=True, color="series2", width=1.4)
    two.label((1.4, 0), "E_1", pos="center", color="series1")
    two.label((4.0, 0.42), "E_2", pos="above", color="series2", gap=3)
