"""A9, Chapter 1, fig:lalg-group-commutator. The group commutator of two rotations moves e_1 by about t^2 e_2.

The point e_1 is moved by e^{-tY}, e^{-tX}, e^{tY} and e^{tX} in turn, with X = L_1, Y = L_2 and t = 0.5, so that it
ends at C(t) e_1 with C(t) = e^{tX} e^{tY} e^{-tX} e^{-tY}. Each step is an arc of a circle on the unit sphere. The
picture looks from the positive x axis, so it shows the y and z coordinates. The program checks the numbers of the
caption: C(t) e_1 = (0.972, 0.226, 0.065), the gap |C(t) e_1 - e_1| = 0.237, and t^2 L_3 e_1 = 0.25 e_2.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

T = 0.5
L1 = np.array([[0, 0, 0], [0, 0, -1], [0, 1, 0]], dtype=float)
L2 = np.array([[0, 0, 1], [0, 0, 0], [-1, 0, 0]], dtype=float)
L3 = L1 @ L2 - L2 @ L1
assert (L3 == np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]])).all()


def expm(A, s):
    """e^{sA} for A = L_i, by the formula of a rotation: I + sin(s) A + (1 - cos(s)) A^2."""
    return np.eye(3) + math.sin(s) * A + (1 - math.cos(s)) * A @ A


STEPS = [(L2, -T, "e^{-tY}"), (L1, -T, "e^{-tX}"), (L2, T, "e^{tY}"), (L1, T, "e^{tX}")]
E1 = np.array([1.0, 0.0, 0.0])
ARCS, p = [], E1
for A, s, name in STEPS:
    ARCS.append(([expm(A, s * k / 40) @ p for k in range(41)], name))
    p = expm(A, s) @ p
END = p
C = expm(L1, T) @ expm(L2, T) @ expm(L1, -T) @ expm(L2, -T)
assert np.allclose(C @ E1, END)
assert np.allclose(np.round(END, 3), [0.972, 0.226, 0.065])
assert round(float(np.linalg.norm(END - E1)), 3) == 0.237
assert np.allclose(T ** 2 * L3 @ E1, [0, 0.25, 0])

ALT = ("The y z plane seen from the positive x axis, with e_1 at the origin. Four arcs, marked e^{-tY}, e^{-tX}, "
       "e^{tY} and e^{tX}, carry the point up, to the right, down below the y axis and back up a little. The path "
       "does not close: it ends at the point (0.226, 0.065), and a dashed arrow from the origin to (0.25, 0) shows the predicted step "
       "t^2 L_3 e_1.")


@figure("a9-lalg-group-commutator", size=(WIDE, 2.6), alt=ALT)
def group_commutator(c):
    c.arrow((-0.6, 0), (0.6, 0), color="muted", width=0.5)
    c.arrow((0, -0.15), (0, 0.65), color="muted", width=0.5)
    c.label((0.6, 0), "y", pos="right", size="footnotesize")
    c.label((0, 0.65), "z", pos="above", size="footnotesize")
    places = ["left", "above", "right", "below right"]
    for k, ((pts, name), pos) in enumerate(zip(ARCS, places)):
        yz = [(q[1], q[2]) for q in pts]
        c.path(yz, color="accent" if k < 3 else "ink", width=0.9 if k < 3 else 1.4, arrow="->")
        mid = yz[20]
        c.label(mid, name, pos=pos, size="footnotesize", halo=True)
    c.point((0, 0), label=r"\mathbf{e}_1", pos="below left")
    c.point((END[1], END[2]), color="accent")
    c.label((END[1], END[2]), r"C(t)\mathbf{e}_1", pos="above right", size="footnotesize", halo=True)
    c.arrow((0, 0), (0.25, 0), color="ink", dash="dashed")
    c.label((0.125, 0), r"t^2 L_3 \mathbf{e}_1", pos="below", size="footnotesize", halo=True)
