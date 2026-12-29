"""F11, Chapter 5, fig:ntyp-subtype. A subtype of A, drawn as a part of A, and the first projection.

On the left the type of pairs (x, u) with u : P(x), with two pairs and a path e between them. On the right the type A
with the shaded part of the points x for which P(x) has an element, the images x and y, the path ap_pr1(e), and a
point z outside the part. The program checks that the pairs and the path lie in the left oval, that x, y and the
image path lie in the part, and that z lies in A but not in the part.
"""

import numpy as np

from f11ntyp import arc, ellipse, inside_ellipse, mid_arrow
from mhb.figlib import figure

W, H = 4.6, 2.1
LEFT = (1.05, 0.95, 0.75, 0.55)
AREA = (3.55, 0.95, 0.95, 0.8)
PART = (3.4, 1.0, 0.62, 0.5)
XU, YV = np.array([0.7, 1.05]), np.array([1.4, 0.85])
X, Y, Z = np.array([3.05, 1.05]), np.array([3.75, 0.85]), np.array([4.15, 0.45])
E = arc(XU, YV, 0.25)
AE = arc(X, Y, 0.25)
assert inside_ellipse(np.vstack([E, XU, YV]), *LEFT)
assert inside_ellipse(np.vstack([AE, X, Y]), *PART) and inside_ellipse(np.vstack([AE, X, Y]), *AREA)
assert inside_ellipse(Z, *AREA) and not inside_ellipse(Z, *PART)
ALT = ("Two ovals. The left oval is the type of pairs, the sum over x in A of P of x, with two points x comma u and "
       "y comma v joined by a path e. An arrow labelled pr one goes to the right oval, the type A. Inside A a shaded "
       "part contains the points x and y, joined by the path ap of pr one applied to e. A point z of A lies outside "
       "the shaded part.")


@figure("f11-ntyp-subtype", size=(W, H), alt=ALT)
def subtype(c):
    c.view(0, W, 0, H)
    c.region(ellipse(*LEFT), color="series1", edge="muted")
    c.label((LEFT[0], LEFT[1] + LEFT[3] + 0.22), r"\textstyle\sum_{x : A} P(x)", pos="center", size="footnotesize")
    c.curve(E, color="ink", width=0.9)
    mid_arrow(c, E, color="ink")
    c.label(E[len(E) // 2], "e", pos="above", size="scriptsize")
    c.point(XU, "(x, u)", pos="below", size="scriptsize")
    c.point(YV, "(y, v)", pos="below", size="scriptsize")
    c.arrow((1.95, 0.95), (2.5, 0.95), label=r"\mathrm{pr}_1", pos="above", at=0.5)
    c.path(ellipse(*AREA), color="muted", closed=True, width=0.7)
    c.label((AREA[0] + 0.75, AREA[1] + 0.72), "A", pos="center", size="footnotesize")
    c.region(ellipse(*PART), color="series1", edge="muted")
    c.curve(AE, color="ink", width=0.9)
    mid_arrow(c, AE, color="ink")
    c.label(AE[len(AE) // 2], r"\mathrm{ap}_{\mathrm{pr}_1}(e)", pos="above", size="scriptsize")
    c.point(X, "x", pos="below", size="scriptsize")
    c.point(Y, "y", pos="below", size="scriptsize")
    c.point(Z, "z", pos="right", size="scriptsize")
