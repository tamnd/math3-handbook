"""F11, Chapter 5, fig:ntyp-embedding. The map f : 1 -> U_0 with value 2 is injective but not an embedding.

On the left the box of 1 with the point star and its loop refl. On the right the oval of U_0 with the point 2 and its
loops refl and ua(exch). The arrow f takes star to 2, and the dashed arrow ap_f takes refl at star to refl at 2. No
arrow reaches ua(exch). The program checks that each loop is closed at its point and turns once, that the drawings
stay in their box and oval, and that the loop ua(exch) is not the end of any drawn arrow.
"""

import math

import numpy as np

from f11ntyp import ellipse, inside_box, inside_ellipse, petal, mid_arrow, shorten, winding
from mhb.figlib import figure

W, H = 4.6, 1.9
BOX = (0.2, 0.3, 1.5, 1.6)
OVAL = (3.25, 0.95, 1.15, 0.72)
S = np.array([0.85, 0.6])
T = np.array([3.25, 0.6])
L_S = petal(S, 90, 0.6, 22)
L_R = petal(T, 125, 0.6, 20)
L_U = petal(T, 55, 0.6, 20)
for lp, q, ang in ((L_S, S, 90), (L_R, T, 125), (L_U, T, 55)):
    u = np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))])
    assert np.allclose(lp[0], q) and np.allclose(lp[-1], q) and abs(winding(lp[:-1], q + 0.3 * u)) == 1
assert inside_box(np.vstack([L_S, S]), *BOX) and inside_ellipse(np.vstack([L_R, L_U, T]), *OVAL)
TOP_S, TOP_R, TOP_U = L_S[len(L_S) // 2], L_R[len(L_R) // 2], L_U[len(L_U) // 2]
F = shorten(S, T, 0.12)
AP = shorten(TOP_S, TOP_R, 0.12)
def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


assert math.isclose(cross(F[1] - F[0], T - S), 0, abs_tol=1e-12)
assert math.isclose(cross(AP[1] - AP[0], TOP_R - TOP_S), 0, abs_tol=1e-12)
assert np.linalg.norm(AP[1] - TOP_U) > 0.3 and np.linalg.norm(F[1] - TOP_U) > 0.3
ALT = ("At the left a box for the type 1 with the point star and a loop refl at star. At the right an oval for U zero "
       "with the point 2 and two loops at it: refl on the left and ua of exch on the right. A solid arrow f goes from "
       "star to 2. A dashed arrow ap f goes from the loop refl at star to the loop refl at 2. No arrow goes to ua of "
       "exch.")


@figure("f11-ntyp-embedding", size=(W, H), alt=ALT)
def embedding(c):
    c.view(0, W, 0, H)
    c.rounded_rect(*BOX, 0.08, color="muted", width=0.6)
    c.label((BOX[0] + 0.15, BOX[3] - 0.15), r"\mathbf{1}", pos="center", size="footnotesize")
    c.path(ellipse(*OVAL), color="muted", closed=True, width=0.6)
    c.label((OVAL[0] + 0.95, OVAL[1] + 0.62), r"\mathcal{U}_0", pos="center", size="footnotesize")
    for lp, col, lab, side in ((L_S, "series1", r"\mathrm{ref\mkern1mu l}_\star", "above"),
                               (L_R, "series1", r"\mathrm{ref\mkern1mu l}_{\mathbf{2}}", "above left"),
                               (L_U, "series2", r"\mathrm{ua}(\mathrm{exch})", "above right")):
        c.curve(lp, color=col, width=0.9)
        mid_arrow(c, lp, color=col, at=0.3)
        c.label(lp[len(lp) // 2], lab, pos=side, color=col, size="scriptsize", gap=1.5)
    c.arrow(*F, label="f", pos="below", at=0.5)
    c.arrow(*AP, label=r"\mathrm{ap}_f", pos="above", at=0.5, dash="dashed", color="muted")
    c.point(S, r"\star", pos="below", size="scriptsize")
    c.point(T, r"\mathbf{2}", pos="below", size="scriptsize")
