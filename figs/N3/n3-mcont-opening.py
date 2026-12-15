"""N3, Chapter 5, fig:mcont-opening.

Continuity at a point with balls. The map f(z) = z + 0.35 z^2 of the plane, written with complex numbers, is drawn
from a copy of the plane on the left to a copy on the right. About f(x) the ball of radius ε is given; the ball of
radius δ about x is mapped into it. The image of the δ-ball, an oval, is shaded on the right.

The method: x = 0.6 + 0.3i, ε = 0.5 and δ = 0.3. The program maps a fine polygon of the boundary circle of the δ-ball
and checks that each image point lies within ε of f(x). It also checks that a larger δ = 0.35 fails, so δ is not
far from the best choice.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def f(z):
    return z + 0.35 * z * z


X = complex(0.6, 0.3)
EPS, DELTA = 0.5, 0.3
CIRC = [X + DELTA * cmath.exp(2j * math.pi * k / 400) for k in range(400)]
IMG = [f(z) for z in CIRC]
assert max(abs(w - f(X)) for w in IMG) < EPS
assert max(abs(f(X + 0.35 * cmath.exp(2j * math.pi * k / 400)) - f(X)) for k in range(400)) > EPS
SHIFT = 3.3
ALT = ("Two panels side by side with an arrow labelled f from left to right. On the left, a point x with a small "
       "shaded disc of radius delta about it. On the right, the point f(x) with a dashed circle of radius epsilon "
       "about it, and inside that circle the shaded image of the small disc, an oval.")


@figure("n3-mcont-opening", size=(FULL, 2.0), alt=ALT)
def opening(c):
    c.view(-0.4, 5.4, -0.5, 1.45)
    c.rounded_rect(-0.3, -0.4, 1.6, 1.35, 0.15, color="muted", width=0.5)
    c.rounded_rect(SHIFT - 0.55, -0.4, SHIFT + 1.95, 1.35, 0.15, color="muted", width=0.5)
    c.label((-0.2, 1.25), "X", pos="below right", size="footnotesize", color="muted")
    c.label((SHIFT - 0.45, 1.25), "Y", pos="below right", size="footnotesize", color="muted")
    c.region([(z.real, z.imag) for z in CIRC], color="series1")
    c.circle((X.real, X.imag), DELTA, color="series1", width=0.8)
    c.point((X.real, X.imag), color="ink", r=1.2)
    c.label((X.real, X.imag), "x", pos="below", size="footnotesize")
    c.segment((X.real, X.imag), (X.real + DELTA, X.imag), color="series1", width=0.5)
    c.label((X.real + DELTA / 2, X.imag), r"\delta", pos="above", size="scriptsize", color="series1")
    fx = f(X)
    c.region([(w.real + SHIFT - 0.4, w.imag) for w in IMG], color="series1")
    c.path([(w.real + SHIFT - 0.4, w.imag) for w in IMG], color="series1", width=0.8, closed=True)
    c.circle((fx.real + SHIFT - 0.4, fx.imag), EPS, color="series2", width=0.8, dash="dashed")
    c.point((fx.real + SHIFT - 0.4, fx.imag), color="ink", r=1.2)
    c.label((fx.real + SHIFT - 0.4, fx.imag), "f(x)", pos="below", size="footnotesize")
    c.segment((fx.real + SHIFT - 0.4, fx.imag), (fx.real + SHIFT - 0.4 + EPS * 0.8, fx.imag + EPS * 0.6),
              color="series2", width=0.5)
    c.label((fx.real + SHIFT - 0.4 + EPS * 0.8, fx.imag + EPS * 0.6), r"\varepsilon", pos="above right",
            size="scriptsize", color="series2")
    c.arrow((1.75, 0.75), (2.6, 0.75), color="ink", width=0.6)
    c.label((2.175, 0.75), "f", pos="above", size="footnotesize")
