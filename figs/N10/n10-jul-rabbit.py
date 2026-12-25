"""N10, Chapter 13, fig:jul-rabbit. The Douady rabbit.

c = -0.1226 + 0.7449i is the root with Im c > 0 of c^3 + 2c^2 + c + 1 = 0, so that f^3(0) = 0 for f(z) = z^2 + c:
the critical point 0 lies on a superattracting cycle of period 3, 0 -> c -> c^2 + c -> 0 (julkit). The filled Julia
set K_c is drawn as the inside of the curve |f^40(z)| = 2 on a grid of 420 by 300 points, simplified to 0.6 of a
cell. The three dots are the cycle, and the hollow dots are the fixed points: alpha = 1/2 - sqrt(1/4 - c), where the
three parts of K_c around the cycle meet, and beta = 1/2 + sqrt(1/4 - c), the tip on the right. Both have
multipliers of modulus greater than 1 (checked), so they repel and lie in J_c. A few steps of the orbit of z = 0.2 -
0.1i, in the accent, go round the cycle and close in on it.
"""

import cmath

from julkit import RABBIT, modulus_field, orbit, outlines, plane

from mhb.figlib import FULL, figure, style
from mhb.figlib.tikz import tint

C = RABBIT
assert abs(C ** 3 + 2 * C ** 2 + C + 1) < 1e-12
CYCLE = orbit(C, 0, 3)
assert abs(CYCLE[3]) < 1e-12
ALPHA = 0.5 - cmath.sqrt(0.25 - C)
BETA = 0.5 + cmath.sqrt(0.25 - C)
assert abs(2 * ALPHA) > 1 and abs(2 * BETA) > 1
X0, X1, Y0, Y1 = -1.55, 1.55, -1.15, 1.15
Z = plane(X0, X1, Y0, Y1, 420, 300)
SHAPES = outlines(modulus_field(C, Z, 40), 2.0, X0, X1, Y0, Y1)
ORB = orbit(C, complex(0.2, -0.1), 9)
assert min(abs(ORB[-1] - z) for z in CYCLE[:3]) < 0.05

ALT = "A rabbit-shaped dark region with a round body, two ears at the upper left and the same two ears turned by 180 degrees at the lower right. An accent path of straight pieces jumps from the body to the two ears and back and comes closer to three marked points; two hollow dots mark alpha and beta."


@figure("n10-jul-rabbit", size=(FULL, 2.6), aspect="equal", alt=ALT)
def rabbit(c):
    c.view(X0, X1, Y0, Y1)
    for s in SHAPES:
        c.path(s, color=None, closed=True, fill=tint("ink", 0.6))
    c.path([(z.real, z.imag) for z in ORB], color="accent", width=style.CTRL)
    for z in CYCLE[:3]:
        c.point((z.real, z.imag), color="accent")
    c.point((ALPHA.real, ALPHA.imag), r"\alpha", pos="left", hollow=True)
    c.point((BETA.real, BETA.imag), r"\beta", pos="right", hollow=True)
