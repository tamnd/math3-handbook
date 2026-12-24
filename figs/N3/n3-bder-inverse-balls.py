"""N3, Chapter 11, fig:bder-inverse-balls.

The balls of the proof of the inverse function theorem for f(x, y) = (x^2 - y^2, 2xy) at a = (1, 0.5), with the
Euclidean norm. Here A = Df(a) is 2|a| = sqrt 5 times a rotation, so |A^(-1)| = 1/sqrt 5, and |Df(p) - A| = 2|p - a|.
The radius r = sqrt 5/4 = 0.559 gives |Df(p) - A| <= 1/(2|A^(-1)|) on the closed ball B(a, r). The ball V about f(a)
has the radius r/(2|A^(-1)|) = 5/8. (a) The ball B(a, r), and in it the set U of points that f maps into V, shaded.
(b) The image f(B(a, r)) and the ball V inside it.

The method: the program checks that the circle of radius 5/8 about f(a) lies inside the image of the boundary circle,
by the distances from f(a) to the image of the boundary, and it finds U as the preimage of V with the complex square
root, z -> sqrt(z) near a.
"""

import cmath
import math

from mhb.figlib import FULL, figure

A = complex(1, 0.5)
R = math.sqrt(5) / 4
RV = 5 / 8
FA = A * A
CIRC = [A + R * cmath.exp(2j * math.pi * k / 360) for k in range(361)]
IMG = [z * z for z in CIRC]
assert min(abs(w - FA) for w in IMG) > RV
VB = [FA + RV * cmath.exp(2j * math.pi * k / 360) for k in range(361)]
U = [cmath.sqrt(w) for w in VB]
assert max(abs(z - A) for z in U) < R
ALT = ("Two panels. Left: a disk around the point a = (1, 0.5) with a smaller shaded oval inside it, the points that "
       "the map sends into the ball V. Right: the image of the disk, a rounded shape around f(a) = (0.75, 1), with a "
       "shaded disk V inside it.")


def pts(zs):
    return [(z.real, z.imag) for z in zs]


@figure("n3-bder-inverse-balls", size=(FULL * 0.8, 2.2), panels=2, share=False, alt=ALT)
def balls(a, b):
    a.view(0.2, 1.8, -0.3, 1.3)
    a.region(pts(U), color="accent", edge="accent")
    a.path(pts(CIRC), color="ink", width=0.8, closed=True)
    a.point((A.real, A.imag), r"a", pos="below right", size="scriptsize")
    a.label((A.real, A.imag + R), r"B(a, r)", pos="above", size="scriptsize")
    a.label((A.real - 0.25, A.imag + 0.12), r"U", pos="left", size="scriptsize", color="accent")
    a.caption = r"$B(a, r)$ and $U = B(a, r) \cap f^{-1}(V)$"
    b.view(min(w.real for w in IMG) - 0.2, max(w.real for w in IMG) + 0.2, min(w.imag for w in IMG) - 0.15,
           max(w.imag for w in IMG) + 0.15)
    b.region(pts(VB), color="accent", edge="accent")
    b.path(pts(IMG), color="ink", width=0.8, closed=True)
    b.point((FA.real, FA.imag), r"f(a)", pos="below right", size="scriptsize")
    b.label((FA.real, FA.imag + RV), r"V", pos="below", size="scriptsize", color="accent")
    b.caption = r"$f(B(a, r))$ and $V$"
