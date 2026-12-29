"""A20, Chapter 2, fig:kmal-realization. The realization of (2, -2; -2, 2) in C^3 from ex:kmal-realization-affine,
drawn over R. The program checks the conditions of a realization: the coroots are the rows of B, the simple roots are
the first two coordinate forms, and <alpha_i^vee, alpha_j> = a_ij. It finds the plane of the coroots (x_1 + x_2 = 0),
checks that K = alpha_1^vee + alpha_2^vee = (0, 0, 1) lies in it and that d = (0, 1, 0) does not, and computes the
forms that vanish on both coroots: the line of delta = alpha_1 + alpha_2."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.space import Camera  # noqa: E402

import numpy as np  # noqa: E402

A = np.array([[2, -2], [-2, 2]])
COROOTS = np.array([[2, -2, 0], [-2, 2, 1]], dtype=float)       # the rows of B, in h = C^3
ROOTS = np.array([[1, 0, 0], [0, 1, 0]], dtype=float)           # the first two coordinate forms, in h*
K = COROOTS[0] + COROOTS[1]
D = np.array([0, 1, 0], dtype=float)
DELTA = ROOTS[0] + ROOTS[1]

assert np.array_equal(COROOTS @ ROOTS.T, A)                     # <alpha_i^vee, alpha_j> = a_ij
NORMAL = np.cross(COROOTS[0], COROOTS[1])                       # the plane of the coroots
assert np.allclose(NORMAL / NORMAL[0], [1, 1, 0])               # it is x_1 + x_2 = 0
assert np.array_equal(K, [0, 0, 1]) and abs(NORMAL @ K) < 1e-12 and abs(NORMAL @ D) > 0.5
assert np.allclose(ROOTS @ K, 0) and np.array_equal(ROOTS @ D, [0, 1])
assert abs(np.linalg.det(np.vstack([COROOTS, D]))) > 0.5         # alpha_1^vee, alpha_2^vee, d are a basis
_, s, vt = np.linalg.svd(COROOTS)                               # the forms that vanish on both coroots
assert s[-1] > 0.5 and len(s) == 2
KER = vt[2]
assert np.allclose(np.cross(KER, DELTA), 0) and np.allclose(COROOTS @ DELTA, 0) and D @ DELTA == 1

ALT = ("Two pictures of a space of dimension 3. On the left, the space h: a shaded plane holds the arrows of the "
       "coroots alpha 1 check and alpha 2 check, which point in nearly opposite directions, and the short arrow K, "
       "their sum, which points straight up; the arrow 2d leaves the plane, and a dashed line joins its tip to the "
       "plane. On the right, the dual space: the arrows "
       "alpha 1 and alpha 2 along two axes, the arrow delta, their sum, and a line through delta, the forms that "
       "vanish on both coroots.")

U = np.array([1.0, -1.0, 0.0]) / np.sqrt(2)                     # an orthonormal frame of the plane
W = np.array([0.0, 0.0, 1.0])
FOOT = D - (D @ NORMAL) / (NORMAL @ NORMAL) * NORMAL           # the foot of d in the plane of the coroots
assert np.allclose(FOOT, [-0.5, 0.5, 0]) and np.linalg.norm(D - FOOT) > 0.7


@figure("a20-kmal-realization", size=(FULL, 2.6), panels=2, view=(-35, 18), share=False, alt=ALT)
def draw(a, b):
    a.camera = Camera(-10, 25)                                 # look at the plane of the coroots from the front
    patch = [3.9 * U * x + W * y for x, y in ((-1, -0.7), (1, -0.7), (1, 1.9), (-1, 1.9))]
    a.polygon3(patch, fill="accent", k=0.8, opacity=0.6)
    o = np.zeros(3)
    a.arrow3(o, COROOTS[0], color="accent", width=1.2, label=r"\alpha_1^\vee", pos="above")
    a.arrow3(o, COROOTS[1], color="accent", width=1.2, label=r"\alpha_2^\vee", pos="above")
    a.arrow3(o, K, color="ink", width=1.0, label="K", pos="right")
    a.arrow3(o, 2.0 * D, color="ink", width=1.0, label="2d", pos="right")
    a.segment3(2.0 * D, 2.0 * FOOT, color="muted", width=0.5, dash="dashed")    # d leaves the plane
    a.point(2.0 * FOOT, r=1.2, color="muted")
    a.caption = r"$\mathfrak{h}$"
    for e in ROOTS:
        b.segment3(-0.5 * e, 1.6 * e, color="muted", width=0.5)
    b.segment3(-0.5 * W, 1.3 * W, color="muted", width=0.5)
    b.segment3(-0.7 * DELTA, 1.75 * DELTA, color="accent", width=0.6, dash="dashed")
    b.arrow3(o, ROOTS[0], color="ink", width=1.0, label=r"\alpha_1", pos="below")
    b.arrow3(o, ROOTS[1], color="ink", width=1.0, label=r"\alpha_2", pos="below right")
    b.arrow3(o, DELTA, color="accent", width=1.2, label=r"\delta", pos="above")
    b.caption = r"$\mathfrak{h}^*$"
