"""N24, Chapter 8, fig:rhpr-winding. The curves G(t), |t| = 1, for three coefficients, with their winding numbers.

The coefficients are (2t - 1)/(t + 3), 2 + t and 1/t^2 + 2/(5t). The program adds the angles between neighboring values and
compares the numbers of turns with 1, 0 and -2.
"""

import cmath
import math

from mhb.figlib import FULL, figure

G = ((lambda t: (2 * t - 1) / (t + 3), 1), (lambda t: 2 + t, 0), (lambda t: 1 / t ** 2 + 0.4 / t, -2))


def value(k, s):
    return G[k][0](cmath.exp(1j * s))


def turns(k, n=2000):
    ps = [value(k, 2 * math.pi * i / n) for i in range(n + 1)]
    return sum(cmath.phase(q / p) for p, q in zip(ps, ps[1:])) / (2 * math.pi)


for _k, (_f, _kappa) in enumerate(G):
    assert abs(turns(_k) - _kappa) < 1e-9
assert min(abs(value(2, 0.01 * i)) for i in range(629)) > 0.59

ALT = ("Three closed curves with arrows and the point 0. Left, a curve goes once around 0 counterclockwise, kappa = 1. Middle, a "
       "circle around 2 does not go around 0, kappa = 0. Right, a curve with a small loop inside a large one goes twice around 0 "
       "clockwise, kappa = -2.")
VIEWS = ((-1.9, 0.9, -1.4, 1.4), (-0.4, 3.4, -1.9, 1.9), (-1.6, 1.8, -1.7, 1.7))
MARKS = ((0.9, 3.9), (1.2, 4.2), (0.7, 2.6, 4.0, 5.6))


@figure("n24-rhpr-winding", size=(FULL * 0.95, 1.9), panels=3, share=False, alt=ALT)
def winding(*panels):
    for k, c in enumerate(panels):
        x0, x1, y0, y1 = VIEWS[k]
        c.view(*VIEWS[k])
        c.segment((x0, 0), (x1, 0), color="muted", width=0.5)
        c.segment((0, y0), (0, y1), color="muted", width=0.5)
        zs = [value(k, 2 * math.pi * i / 360) for i in range(360)]
        c.path([(z.real, z.imag) for z in zs], color="series1", width=1.3, closed=True)
        for s in MARKS[k]:
            a, b = value(k, s), value(k, s + 0.04)
            c.arrow((a.real, a.imag), (b.real, b.imag), color="series1", width=1.3)
        c.point((0, 0), color="ink", r=1.9)
        c.label((0, 0), "0", pos="below left", size="footnotesize", gap=3)
        c.caption = rf"$\kappa = {G[k][1]}$"
