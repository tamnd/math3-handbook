"""F11, Chapter 10, fig:freu-wedge. The wedge connectivity lemma as a square.

The product A x B is a square with A along the bottom and B up the left side. The section f is given on the bottom
side A x {b_0}, the section g on the left side {a_0} x B, and the path p joins f(a_0) and g(b_0) at the corner
(a_0, b_0). The tinted inside is the section h that the lemma gives. The program checks that the two given sides
meet only at the corner.
"""

import numpy as np

from mhb.figlib import figure

W, H = 3.0, 2.5
X0, Y0, S = 0.6, 0.5, 1.8          # the corner (a_0, b_0) and the side of the square
BOTTOM = np.array([(X0, Y0), (X0 + S, Y0)])
LEFTS = np.array([(X0, Y0), (X0, Y0 + S)])
assert np.allclose(BOTTOM[0], LEFTS[0]) and BOTTOM[1, 1] == Y0 and LEFTS[1, 0] == X0

ALT = ("A square standing for A x B. Its bottom side is drawn thick and labeled f on A x {b_0}; its left side is "
       "drawn thick in a second colour and labeled g on {a_0} x B. At the bottom left corner (a_0, b_0) a point is "
       "labeled p. The inside is tinted and labeled h.")


@figure("f11-freu-wedge", size=(W, H), alt=ALT)
def wedge(c):
    c.view(0, W, 0, H)
    sq = [(X0, Y0), (X0 + S, Y0), (X0 + S, Y0 + S), (X0, Y0 + S)]
    c.region(sq, color="accent")
    c.path([sq[1], sq[2], sq[3]], color="muted", width=0.5)
    c.path(BOTTOM, color="accent", width=1.6)
    c.path(LEFTS, color="ink", width=1.6)
    c.label((X0 + S / 2, Y0), "f", pos="below", color="accent")
    c.label((X0 + S, Y0), r"A \times \{b_0\}", pos="below left", size="footnotesize", gap=8.0)
    c.label((X0, Y0 + S / 2), "g", pos="left", color="ink")
    c.label((X0, Y0 + S), r"\{a_0\} \times B", pos="above right", size="footnotesize")
    c.point((X0, Y0), "p", pos="below left")
    c.label((X0 + S / 2 + 0.1, Y0 + S / 2), "h", pos="center")
