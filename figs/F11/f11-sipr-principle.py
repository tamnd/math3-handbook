"""F11, Chapter 11, fig:sipr-principle. The precategory of structures as a picture over a precategory.

Below, two objects x and y of a precategory A with an isomorphism f from x to y. Above each object, a box for the
set P(x) or P(y) of its structures, with a few elements as dots, and a dashed line down to the object. The
structures alpha in P(x) and beta in P(y) are joined by an arrow, the morphism (f, h) of Str_(P, H)(A), where h is
an element of H_(alpha beta)(f), the proof that f preserves the structure.

The program checks that the dots lie inside their boxes, that the arrow (f, h) leaves the box of x and enters the box
of y, that the arrow f and the arrow (f, h) lie one above the other, and that the frame holds the names of the sets.
"""

import numpy as np

from mhb.figlib import figure
from mhb.figlib.tikz import text_size, tint

CM = 1 / 2.54
W, H = 4.25, 2.1
YO = 0.3                                         # the row of the objects
X, Y = 1.25, 3.05                                # the abscissae of x and y
BOX = 0.45                                       # half the width of a box of structures
Y0B, Y1B = 0.85, 1.85                            # the bottom and the top of the boxes
LEVEL = 1.32                                     # the height of alpha and beta
ALPHA, BETA = np.array([X, LEVEL]), np.array([Y, LEVEL])
OTHERS = [np.array([X - 0.22, 1.62]), np.array([X + 0.2, 1.66]), np.array([X - 0.18, 1.05]),
          np.array([Y + 0.22, 1.63]), np.array([Y - 0.2, 1.07])]
for p in [ALPHA, BETA] + OTHERS:
    centre = X if abs(p[0] - X) < BOX else Y
    assert abs(p[0] - centre) < BOX - 0.1 and Y0B + 0.1 < p[1] < Y1B - 0.1
A0, A1 = ALPHA + np.array([0.07, 0]), BETA - np.array([0.07, 0])
assert A0[0] < X + BOX and A1[0] > Y - BOX
F0, F1 = np.array([X + 0.12, YO]), np.array([Y - 0.12, YO])
assert np.isclose(A0[0] - X, F0[0] - X, atol=0.06) and LEVEL - YO > 0.8
wpx = text_size("P(x)", "footnotesize")[0] * CM
assert X - BOX - 0.05 - wpx > 0 and Y + BOX + 0.05 + wpx < W

ALT = ("Two objects x and y at the bottom, in a row labeled A at the left, with an arrow f from x to y. "
       "Above x a box labeled P(x) with four dots, one of them alpha; above y a box labeled P(y) with three dots, "
       "one of them beta. Dashed lines join each box to its object. An arrow labeled (f, h) goes from alpha to beta.")


@figure("f11-sipr-principle", size=(W, H), alt=ALT)
def principle(c):
    c.view(0, W, 0, H)
    for cx, name, side in ((X, "P(x)", "left"), (Y, "P(y)", "right")):
        c.rounded_rect(cx - BOX, Y0B, cx + BOX, Y1B, 0.12, color="muted", width=0.5, fill=tint("series3", 0.88))
        sx = cx - BOX - 0.05 if side == "left" else cx + BOX + 0.05
        c.label((sx, Y1B - 0.12), name, pos=side, size="footnotesize")
        c.path([(cx, Y0B - 0.03), (cx, YO + 0.11)], color="muted", width=0.5, dash="dashed")
    c.label((X, YO), "x", pos="center", size="footnotesize")
    c.label((Y, YO), "y", pos="center", size="footnotesize")
    c.label((0.3, YO), r"\mathcal{A}", pos="center", size="footnotesize")
    c.path([F0, F1], color="series1", width=0.8, arrow="->")
    c.label((F0 + F1) / 2 + np.array([0, 0.03]), "f", pos="above", size="scriptsize", color="series1")
    c.path([A0, A1], color="series1", width=0.8, arrow="->")
    c.label((A0 + A1) / 2 + np.array([0, 0.03]), "(f, h)", pos="above", size="scriptsize", color="series1")
    for p in OTHERS:
        c.point(p, r=1.5)
    c.point(ALPHA, r=1.5, label=r"\alpha", pos="below", size="scriptsize")
    c.point(BETA, r=1.5, label=r"\beta", pos="below", size="scriptsize")
