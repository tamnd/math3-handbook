"""G12, Chapter 2, fig:gexp-opening.

(a) The rotation vectors a = (pi/2, 0, 0) and b = (0, pi/2, 0), their sum, and the rotation vector c of the product
exp(a) exp(b), which turns first about y and then about x. (b) The product sends e_1 to e_2, e_2 to e_3 and e_3 to e_1,
and the arrows run on the circle around the axis (1, 1, 1).

The program checks c = 1.2092 (1, 1, 1) with unit quaternions, the length 127.28 degrees of the sum, and the images.
"""

import math

import numpy as np

from g12gexpkit import qexp, qlog, qmul
from mhb.figlib import FULL, figure

A, B = np.array([math.pi / 2, 0, 0]), np.array([0, math.pi / 2, 0])
Q = qmul(qexp(A), qexp(B))
C = qlog(Q)
assert np.allclose(C, 1.2092 * np.ones(3), atol=5e-5)
assert abs(math.degrees(np.linalg.norm(A + B)) - 127.28) < 5e-3 and abs(math.degrees(np.linalg.norm(C)) - 120) < 1e-9


def turn(v, t):
    """The turn of the vector v by the angle t about (1, 1, 1)."""
    q = qexp(t / math.sqrt(3) * np.ones(3))
    return qmul(qmul(q, np.concatenate([[0], v])), q * np.array([1, -1, -1, -1]))[1:]


E = np.eye(3)
for i in range(3):
    image = qmul(qmul(Q, np.concatenate([[0], E[i]])), Q * np.array([1, -1, -1, -1]))[1:]
    assert np.allclose(image, E[(i + 1) % 3]) and np.allclose(turn(E[i], 2 * math.pi / 3), image)
ALT = ("On the left three axes in space with the vectors a and b along two of them, their sum in the plane of both, and the "
       "vector c, which points up from this plane. On the right three unit vectors along the axes, a dashed axis between "
       "them, and three arrows that lead from each vector to the next one.")


@figure("g12-gexp-opening", size=(FULL, 2.35), panels=2, share=False, view=(-22, 24), alt=ALT)
def picture(l, r):
    for k, (n, pos) in enumerate((("x", "below"), ("y", "right"), ("z", "above"))):
        l.path([np.zeros(3), 2.0 * E[k]], color="muted", width=0.5, arrow="->")
        l.label(2.0 * E[k], n, pos=pos, color="muted")
        r.path([np.zeros(3), 1.05 * E[k]], color="ink", width=0.9, arrow="->")
        r.label(1.05 * E[k], rf"\mathbf{{e}}_{k + 1}", pos=("below left", "right", "above")[k])
    foot = C * np.array([1, 1, 0])
    l.path([C, foot], color="muted", width=0.5, dash="dashed")
    l.path([A, A + B, B], color="muted", width=0.5, dash="dashed")
    l.arrow(np.zeros(3), A, color="ink", width=1.0)
    l.arrow(np.zeros(3), B, color="ink", width=1.0)
    l.arrow(np.zeros(3), A + B, color="ink", width=1.0)
    l.arrow(np.zeros(3), C, color="accent", width=1.4)
    l.label(A, r"\mathbf{a}", pos="left", gap=4)
    l.label(B, r"\mathbf{b}", pos="above", gap=4)
    l.label(A + B, r"\mathbf{a} + \mathbf{b}", pos="below right", gap=3)
    l.label(C, r"\mathbf{c}", pos="right", gap=3, color="accent")
    r.path([-0.25 * np.ones(3), 1.0 * np.ones(3)], color="muted", width=0.6, dash="dashed")
    r.label(1.0 * np.ones(3), "(1, 1, 1)", pos="above right", gap=2, color="muted", size="footnotesize")
    for k in range(3):
        r.path([turn(E[k], t) for t in np.linspace(math.radians(9), math.radians(111), 30)], color="accent", width=1.2, arrow="->")
    l.caption, r.caption = "the rotation vectors", "the product"
