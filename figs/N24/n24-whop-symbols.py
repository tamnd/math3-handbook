"""N24, Chapter 9, fig:whop-symbols. Four closed curves sigma(R) with the winding numbers 0, 1, -1 and 2.

The program follows w = tan(s/2) for s from -pi to pi, adds the angles between neighboring values, and compares the number of
turns around 0 with the winding number.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def t(w):
    return (w - 1j) / (w + 1j)


SYMBOLS = ((lambda w: (w + 0.5j) / (w + 1j), 0), (lambda w: (w - 1j) / (w + 1j), 1),
           (lambda w: (w + 2j) / (w - 1j), -1), (lambda w: (5 * t(w) ** 2 + 2 * t(w)) / 7, 2))


def value(k, s):
    return SYMBOLS[k][0](math.tan(s / 2)) if abs(s) < math.pi - 1e-9 else complex(1)


def turns(k, n=2000):
    ps = [value(k, -math.pi + 2 * math.pi * i / n) for i in range(n + 1)]
    return sum(cmath.phase(q / p) for p, q in zip(ps, ps[1:])) / (2 * math.pi)


for _k, (_f, _kappa) in enumerate(SYMBOLS):
    assert abs(turns(_k) - _kappa) < 1e-9 and abs(_f(1e9) - 1) < 1e-6 and abs(_f(-1e9) - 1) < 1e-6

ALT = ("Four closed curves with arrows, a dot at 1 and a cross at 0. First, a small circle from 1/2 to 1 with the cross outside. "
       "Second, the unit circle, run counterclockwise. Third, a circle from minus 2 to 1, run clockwise. Fourth, a curve with a "
       "small loop inside a large one, that goes twice around the cross counterclockwise.")
VIEWS = ((-0.35, 1.45, -0.9, 0.9), (-1.35, 1.6, -1.475, 1.475), (-2.3, 1.6, -1.95, 1.95), (-1.05, 1.45, -1.25, 1.25))
MARKS = ((-1.6, 1.6), (-1.6, 1.6), (-1.6, 1.6), (-2.2, -0.1, 2.2))


@figure("n24-whop-symbols", size=(FULL * 0.95, 1.55), panels=4, share=False, alt=ALT)
def symbols(*panels):
    for k, c in enumerate(panels):
        x0, x1, y0, y1 = VIEWS[k]
        c.view(*VIEWS[k])
        c.segment((x0, 0), (x1, 0), color="muted", width=0.4)
        c.segment((0, y0), (0, y1), color="muted", width=0.4)
        zs = [value(k, -math.pi + 2 * math.pi * i / 240) for i in range(240)]
        c.path([(z.real, z.imag) for z in zs], color="series1", width=1.2, closed=True)
        for s in MARKS[k]:
            a, b = value(k, s), value(k, s + 0.06)
            c.arrow((a.real, a.imag), (b.real, b.imag), color="series1", width=1.2)
        e = 0.035 * (x1 - x0)
        for d in (1, -1):
            c.segment((-e, -d * e), (e, d * e), color="ink", width=1.0)
        c.point((1, 0), color="ink", r=1.8)
        c.label((1, 0), "1", pos="above right", size="scriptsize", gap=2)
        c.caption = rf"$\kappa = {SYMBOLS[k][1]}$"
