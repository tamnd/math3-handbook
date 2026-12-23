"""P8, Chapter 2, fig:rvd-frame. Three unit vectors with equal angles, and a vector from its three products.

Panel (a) draws u_k = (cos(2 pi k/3), sin(2 pi k/3)). Panel (b) draws the arrows (2/3) <x, u_k> u_k for x = (1.2, 0.9),
one after the other. The program checks that the sum of u_k u_k^T is (3/2) I and that the last arrow ends at x.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

U = np.array([(math.cos(2 * math.pi * k / 3), math.sin(2 * math.pi * k / 3)) for k in range(3)])
assert np.allclose(U.T @ U, 1.5 * np.eye(2))
X = np.array([1.2, 0.9])
STEPS = [2 / 3 * float(X @ u) * u for u in U]
assert np.allclose(sum(STEPS), X)

ALT = ("Two panels. (a) Three arrows of length 1 from the origin to a dashed circle, at 0, 120 and 240 degrees. "
       "(b) An arrow from the origin to x = (1.2, 0.9), and a path of three arrows from the origin to x. The first is a "
       "long one along the first axis, the second a short one up and to the left, and the third a long one up and to "
       "the right.")


@figure("p8-rvd-frame", size=(WIDE, 1.9), panels=2, share=False, alt=ALT)
def frame(a, b):
    a.view(-1.35, 1.45, -1.2, 1.2)
    a.circle((0, 0), 1, color="muted", width=0.5, dash="dashed")
    for k, (u, pos) in enumerate(zip(U, ("right", "above left", "below left"))):
        a.arrow((0, 0), tuple(u), color="accent", width=1.1)
        a.label(tuple(u), f"u_{k}", pos=pos, size="footnotesize")
    a.point((0, 0), color="ink", r=1.2)
    a.caption = "three unit vectors"
    b.view(-0.15, 1.45, -0.2, 1.17)
    b.arrow((0, 0), tuple(X), color="ink", width=0.8, dash="dashed")
    p = np.zeros(2)
    for s in STEPS:
        b.arrow(tuple(p), tuple(p + s), color="accent", width=1.1)
        p = p + s
    b.point((0, 0), color="ink", r=1.2)
    b.label(tuple(X), "x", pos="above", size="footnotesize")
    b.label((0.4, 0), r"\frac23 \langle x, u_0 \rangle u_0", pos="below", size="footnotesize")
    b.label((1.0, 0.5), r"\frac23 \langle x, u_2 \rangle u_2", pos="right", size="footnotesize")
    b.caption = "$x$ from its products"
