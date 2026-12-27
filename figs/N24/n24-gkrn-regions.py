"""N24, Chapter 11, fig:gkrn-regions. The curve of a(z) = z^2 + z/2 with the winding numbers of its regions.

On each ray from 0 the curve has two points, because the angle of a(e^{it}) grows from 0 to 4 pi. The inner points bound
the region with the winding number 2, and the outer points bound the union of the regions 2 and 1. The program computes
the winding numbers at the places of the large numbers and at the five dots by adding angles.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

N = 720
T = 2 * math.pi * np.arange(N + 1) / N
CURVE = np.exp(2j * T) + np.exp(1j * T) / 2


def turns(w):
    v = CURVE - w
    return np.angle(v[1:] / v[:-1]).sum() / (2 * math.pi)


ANGLE = np.concatenate([[0], np.cumsum(np.angle(CURVE[1:] / CURVE[:-1]))])
assert np.all(np.diff(ANGLE) > 0) and math.isclose(ANGLE[-1], 4 * math.pi)
PHI = np.linspace(0, 2 * math.pi, 361)
R1, R2 = (np.interp(PHI + 2 * math.pi * k, ANGLE, abs(CURVE)) for k in (0, 1))
INNER = np.minimum(R1, R2) * np.exp(1j * PHI)
OUTER = np.maximum(R1, R2) * np.exp(1j * PHI)
DOTS = {0: (2, "0"), -0.5: (2, r"-\frac12"), 1j: (1, "i"), 1: (1, "1"), 2: (0, "2")}
NUMBERS = {-0.3 - 0.33j: 2, 0.42 - 0.98j: 1, 1.45 + 1.15j: 0}
for _w, (_k, _) in DOTS.items():
    assert abs(turns(_w) - _k) < 1e-9
for _w, _k in NUMBERS.items():
    assert abs(turns(_w) - _k) < 1e-9


def xy(z):
    return [(w.real, w.imag) for w in z]


ALT = ("A closed curve in the complex plane that runs twice around 0 and crosses itself once, at the left on the real axis. "
       "The inner region has the number 2, the crescent around it the number 1, and the outside the number 0. Dots at 0 and "
       "-1/2 lie in the inner region, dots at i and 1 in the crescent, and a dot at 2 outside.")


@figure("n24-gkrn-regions", size=(FULL * 0.62, 2.9), alt=ALT)
def picture(c):
    c.region(xy(OUTER), color="series1", k=0.86)
    c.region(xy(INNER), color="series1", k=0.66)
    c.axes(-1.5, 2.3, -1.5, 1.5, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=(), yticks=(),
           over=0.15, zero="")
    c.polyline(xy(CURVE[::3]), color="series1", width=1.2)
    for t in (0.55, 0.55 + math.pi):
        p, q = (cmath.exp(2j * s) + cmath.exp(1j * s) / 2 for s in (t, t + 0.06))
        c.arrow((p.real, p.imag), (q.real, q.imag), color="series1", width=1.2)
    for w, (_, name) in DOTS.items():
        w = complex(w)
        c.point((w.real, w.imag), color="ink", r=1.8)
        c.label((w.real, w.imag), name, pos="below right" if w != -0.5 else "above", size="scriptsize", gap=3)
    for w, k in NUMBERS.items():
        c.label((w.real, w.imag), str(k), pos="center", size="large", color="series1")
