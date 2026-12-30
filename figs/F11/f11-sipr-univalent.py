"""F11, Chapter 11, fig:sipr-univalent. The proof that the precategory of sets is univalent.

Four types in a row: the paths (X, u) = (Y, v) between two sets, the paths X = Y between the carriers, the
equivalences X ~ Y, and the isomorphisms (X, u) = (Y, v) of the precategory. Three straight arrows between neighbors
carry the names of the three equivalences of the proof: ap of the first projection, idtoeqv and tot(phi). A curved
arrow below goes from the first type to the last and carries the name idtoiso. The program places the four names one
after the other, checks that each arrow is long enough for its label, and checks that the curve stays below the row.
"""

import numpy as np

from mhb.figlib import figure
from mhb.figlib.tikz import text_size

CM = 1 / 2.54
SIZE = "footnotesize"
NAMES = [r"(X, u) = (Y, v)", r"X = Y", r"X \simeq Y", r"(X, u) \cong (Y, v)"]
MAPS = [r"\mathrm{ap}_{\mathrm{pr}_1}", r"\mathrm{idtoeqv}", r"\mathrm{tot}(\varphi)"]
MARGIN, GAP, ARROW = 0.06, 0.09, 0.72
Y0 = 1.05
HALF = [text_size(t, SIZE)[0] * CM / 2 for t in NAMES]
CENTRES, ENDS = [], []
x = MARGIN
for k, h in enumerate(HALF):
    CENTRES.append(x + h)
    x += 2 * h
    if k < 3:
        ENDS.append((x + GAP, x + GAP + ARROW))
        x += 2 * GAP + ARROW
W, H = x + MARGIN, 1.42
assert W <= 5.35
for k, (a, b) in enumerate(ENDS):
    assert text_size(MAPS[k], "scriptsize")[0] * CM < b - a, k

T = np.linspace(0, 1, 61)
P0 = np.array([CENTRES[0], Y0 - 0.16])
P1 = np.array([CENTRES[-1], Y0 - 0.16])
CTRL = np.array([(P0[0] + P1[0]) / 2, Y0 - 1.06])
CURVE = (1 - T)[:, None] ** 2 * P0 + 2 * ((1 - T) * T)[:, None] * CTRL + T[:, None] ** 2 * P1
LOW = CURVE[30]
assert np.isclose(LOW[1], Y0 - 0.61) and CURVE[:, 1].max() <= Y0 - 0.16 + 1e-9
assert LOW[1] - 0.25 > 0

ALT = ("Four types in a row: (X, u) = (Y, v), then X = Y, then X equivalent to Y, then (X, u) isomorphic to (Y, v). "
       "Arrows between neighbors are labeled ap pr 1, idtoeqv and tot of phi. A curved arrow below the row goes from "
       "the first type to the last and is labeled idtoiso.")


@figure("f11-sipr-univalent", size=(W, H), alt=ALT)
def univalent(c):
    c.view(0, W, 0, H)
    for t, cx in zip(NAMES, CENTRES):
        c.label((cx, Y0), t, pos="center", size=SIZE)
    for k, (a, b) in enumerate(ENDS):
        c.path([(a, Y0), (b, Y0)], color="series1", width=0.7, arrow="->")
        c.label(((a + b) / 2, Y0 + 0.05), MAPS[k], pos="above", size="scriptsize", color="series1")
    c.path(CURVE, color="series2", width=0.7, arrow="->")
    c.label(LOW - np.array([0, 0.02]), r"\mathrm{idtoiso}", pos="below", size="scriptsize", color="series2")
