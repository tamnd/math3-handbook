"""F11, Chapter 11, fig:sipr-skeleton. The skeleton of the finite sets and the finite sets themselves.

Two tinted boxes. In the left box, the objects 0, 1, 2, 3 of the precategory F of finite sets by size; at 2 a solid
loop, the exchange as an isomorphism 2 = 2, and no dashed loop, since N is a set. In the right box, the finite sets
Fin(0), ..., Fin(3); at Fin(2) a dashed loop ua(exch), a path that is not refl. An arrow J goes from the left box to
the right box. Solid arrows are isomorphisms and dashed curves are paths, as in the other figures of the chapter.

The program checks that the exchange is a bijection of Fin(2) other than the identity, that the loops start at the
side of the names and stay inside their boxes, and that the labels fit in the frame.
"""

import numpy as np

from mhb.figlib import figure
from mhb.figlib.tikz import text_size, tint

CM = 1 / 2.54
EXCH = {0: 1, 1: 0}
assert sorted(EXCH.values()) == [0, 1] and any(EXCH[v] != v for v in EXCH)

W, H = 4.25, 2.0
ROWS = [1.45, 1.1, 0.75, 0.4]
XL, XR = 1.2, 2.9
LEFT_BOX, RIGHT_BOX = (0.12, 1.5), (2.15, 4.15)
Y0B, Y1B = 0.18, 1.88
L = 0.42


def petal(o, phi, m=2):
    span = 90 / m
    th = np.radians(np.linspace(phi - span, phi + span, 61))
    r = L * np.cos(m * (th - np.radians(phi)))
    return o + np.stack([r * np.cos(th), r * np.sin(th)], axis=1)


HALF_R = text_size(r"\mathrm{Fin}(2)", "footnotesize")[0] * CM / 2
HALF_L = text_size("2", "footnotesize")[0] * CM / 2
O_L = np.array([XL - HALF_L - 0.04, ROWS[2]])
O_R = np.array([XR + HALF_R + 0.04, ROWS[2]])
ISO, PATH = petal(O_L, 180), petal(O_R, 0)
assert ISO[:, 0].min() > LEFT_BOX[0] + 0.3 and PATH[:, 0].max() < RIGHT_BOX[1] - 0.5
assert np.abs(ISO[:, 1] - ROWS[2]).max() < (ROWS[1] - ROWS[2]) - 0.12
assert ISO[:, 0].min() - 0.03 - text_size(r"\mathrm{exch}", "scriptsize")[0] * CM > LEFT_BOX[0]
assert PATH[:, 0].max() + 0.03 + text_size(r"\mathrm{ua}(\mathrm{exch})", "scriptsize")[0] * CM < RIGHT_BOX[1]
assert LEFT_BOX[1] < XR - HALF_R and RIGHT_BOX[1] < W

ALT = ("Two shaded boxes. The left box, labeled F, holds the numbers 0, 1, 2, 3 in a column; a solid loop labeled exch "
       "goes from 2 back to 2. The right box, labeled FinSet, holds Fin(0), Fin(1), Fin(2), Fin(3) in a column; a "
       "dashed loop labeled ua of exch goes from Fin(2) back to Fin(2). An arrow labeled J goes from the left box to "
       "the right box.")


@figure("f11-sipr-skeleton", size=(W, H), alt=ALT)
def skeleton(c):
    c.view(0, W, 0, H)
    for (x0, x1), title in ((LEFT_BOX, r"\mathcal{F}"), (RIGHT_BOX, r"\mathsf{FinSet}")):
        c.rounded_rect(x0, Y0B, x1, Y1B, 0.12, color="muted", width=0.5, fill=tint("series3", 0.88))
        c.label(((x0 + x1) / 2, Y1B - 0.15), title, pos="center", size="footnotesize")
    for n, y in enumerate(ROWS):
        c.label((XL, y), str(n), pos="center", size="footnotesize")
        c.label((XR, y), rf"\mathrm{{Fin}}({n})", pos="center", size="footnotesize")
    c.path(ISO, color="series1", width=0.8, arrow="->")
    c.label(ISO[30] - np.array([0.03, 0]), r"\mathrm{exch}", pos="left", size="scriptsize", color="series1")
    c.path(PATH, color="series2", width=0.8, dash="dashed")
    c.label(PATH[30] + np.array([0.03, 0]), r"\mathrm{ua}(\mathrm{exch})", pos="right", size="scriptsize",
            color="series2")
    c.path([(LEFT_BOX[1] + 0.06, ROWS[1]), (RIGHT_BOX[0] - 0.06, ROWS[1])], color="ink", width=0.8, arrow="->")
    c.label(((LEFT_BOX[1] + RIGHT_BOX[0]) / 2, ROWS[1] + 0.03), "J", pos="above", size="scriptsize")
