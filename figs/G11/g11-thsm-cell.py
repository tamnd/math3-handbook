"""G11, Chapter 3, fig:thsm-cell. A unit section on the boundary of a cell of dimension 2, in the trivialization h_alpha.

(a) The coordinate map is f(x) = x on the circle, of degree 1. The cone extension g(x) = |x| f(x/|x|) = x has a zero at the centre,
and by @lem:thsm-obstruction-cells every extension has a zero. (b) The coordinate map has the angle 0.6 sin(t) at the point
(cos t, sin t), so its degree is 0. The field with the angle 0.6 y at the point (x, y) extends it over the disc without zeros.
The program checks the two degrees by adding the changes of the angle, and that the field of (b) agrees with f on the circle.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure


def fa(x, y):
    return complex(x, y)


def fb(x, y):
    return cmath.exp(0.6j * y)


def degree(f, n=400):
    total, prev = 0.0, f(1.0, 0.0)
    for k in range(1, n + 1):
        t = 2 * math.pi * k / n
        cur = f(math.cos(t), math.sin(t))
        total += cmath.phase(cur / prev)
        prev = cur
    return round(total / (2 * math.pi))


assert degree(fa) == 1 and degree(fb) == 0
for t in np.linspace(0, 6.2, 20):
    assert abs(fb(math.cos(t), math.sin(t)) - cmath.exp(0.6j * math.sin(t))) < 1e-12
BOUND = [2 * math.pi * k / 12 for k in range(12)]
INNER = [(r * math.cos(t), r * math.sin(t)) for r in (0.5,) for t in [2 * math.pi * k / 8 for k in range(8)]]
LEN = 0.3

ALT = ("Two panels, each a disc, the cell alpha in the trivialization. On the left, arrows at twelve points of the boundary circle "
       "point straight outwards, so they turn once as the point goes round. Shorter arrows inside also point outwards, and the "
       "centre is marked as a zero. On the right, the arrows on the boundary all point almost to the right, with a slight tilt "
       "that goes up and down once; they do not turn round. Arrows of the same kind fill the inside of the disc, and there is "
       "no zero.")


def arrow(a, x, y, f, scale):
    v = f(x, y)
    u = LEN * scale * v / abs(v) if scale > 0 else 0
    a.arrow((x, y), (x + u.real, y + u.imag), color="accent", width=0.8)


@figure("g11-thsm-cell", size=(FULL, 2.3), panels=2, alt=ALT)
def cell(a, b):
    for c, f in ((a, fa), (b, fb)):
        c.region([(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * math.pi, 97)], color="accent", k=0.9)
        c.circle((0, 0), 1.0, color="ink", width=0.9)
        for t in BOUND:
            arrow(c, math.cos(t), math.sin(t), f, 1.0)
    for x, y in INNER:
        arrow(a, x, y, fa, 0.6)
    a.point((0, 0), "0", pos="below", gap=3)
    a.label((-0.72, 0.72), r"\alpha", pos="above left", gap=6)
    for x in (-0.5, 0.0, 0.5):
        for y in (-0.5, 0.0, 0.5):
            arrow(b, x, y, fb, 0.8)
    b.label((-0.72, 0.72), r"\alpha", pos="above left", gap=6)
