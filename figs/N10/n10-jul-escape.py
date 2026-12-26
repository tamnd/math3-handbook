"""N10, Chapter 13, fig:jul-escape. The regions |f^n(z)| <= 2 for c = -0.75 + 0.1i.

By thm:jul-escape the filled Julia set is the intersection of the nested regions f^{-n}(D_2) = {|f^n(z)| <= 2}. They
are drawn for n = 0, 1, 2, 3, 5, 10 and 30, darker for larger n, as the insides of the level curves on a grid of 480
by 300 points over [-1.9, 1.9] x [-1.2, 1.2] (julkit), simplified to 0.6 of a cell. The program checks that the
regions are nested at the grid points and that the orbit of 0 leaves the disc of radius 2 at step 33, so this c lies
outside M and K_c is a Cantor set (thm:jul-dichotomy), which the grid cannot show.
"""

import numpy as np
from julkit import modulus_field, outlines, plane

from mhb.figlib import FULL, figure, style
from mhb.figlib.tikz import tint

C = complex(-0.75, 0.1)
X0, X1, Y0, Y1 = -1.9, 1.9, -1.2, 1.2
Z = plane(X0, X1, Y0, Y1, 480, 300)
NS = [1, 2, 3, 5, 10, 30]
FIELDS = [modulus_field(C, Z, n) for n in NS]
for a, b in zip(FIELDS, FIELDS[1:]):
    assert np.all((b <= 2) <= (a <= 2))
LEVELS = [outlines(F, 2.0, X0, X1, Y0, Y1) for F in FIELDS]
SHADES = [0.88, 0.78, 0.68, 0.56, 0.42, 0.2]

z, step = 0, 0
while abs(z) <= 2:
    z, step = z * z + C, step + 1
assert step == 33

ALT = ("Nested regions inside the disc of radius 2: an oval, then a flatter shape pointed at the top and the bottom, "
       "then shapes that follow the innermost one more and more closely; the darkest one is a single tilted body "
       "with a jagged edge, long along the real axis, with deep curled inlets.")


@figure("n10-jul-escape", size=(FULL, 2.4), aspect="equal", alt=ALT)
def escape(c):
    c.view(-2.05, 2.05, Y0, Y1)
    c.circle((0, 0), 2.0, color="muted", width=style.AXIS)
    for shapes, k in zip(LEVELS, SHADES):
        for s in shapes:
            c.path(s, color=None, closed=True, fill=tint("ink", k))
    c.label((0, 0), "0", pos="below", size="footnotesize", color="white")
    for x in (-2, 2):
        c.label((x, 0), f"{x}", pos="right" if x < 0 else "left", size="footnotesize")
