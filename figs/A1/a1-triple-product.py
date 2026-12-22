"""A1, Chapter 1, fig:triple-product.

The box on u, v, w has volume |u . (v x w)|: base area times height, here 6 times 2 = 12.

The method: the program computes v x w and u . (v x w) = 12, the base area |u x v| = 6 and the height of w over the
base, (u x v) . w / |u x v| = 2, and checks 6 * 2 = 12. With the camera of the figure it finds the corner farthest
from the eye and draws the three edges at that corner dotted.
"""

import itertools

import numpy as np

from mhb.figlib import Camera, figure

U, V, W = np.array([2, 0, 0]), np.array([1, 3, 0]), np.array([1, 1, 2])
assert tuple(np.cross(V, W)) == (6, -2, -2) and U @ np.cross(V, W) == 12
assert np.linalg.norm(np.cross(U, V)) == 6 and np.cross(U, V) @ W / 6 == 2
VIEW = (-165, 18)
CORNER = {k: k[0] * U + k[1] * V + k[2] * W for k in itertools.product((0, 1), repeat=3)}
HIDDEN = min(CORNER, key=lambda k: Camera(*VIEW).depth(CORNER[k]))      # the corner farthest from the eye
assert sum(HIDDEN) >= 2          # the hidden corner is not the tip of one of the three vectors
FOOT = np.array([W[0], W[1], 0])


ALT = ("A slanted box on arrows u, v and w from one corner. The base on u and v is shaded and marked 6. A dashed "
       "segment marked 2 drops from the tip of w to the base. The three edges at the far corner are dotted.")


@figure("a1-triple-product", size=(2.45, 2.4), view=VIEW, alt=ALT)
def box(c):
    base = [CORNER[k] for k in [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]]
    c.polygon3(base, k=0.85, opacity=0.85, edge=None)
    for k in CORNER:                  # the twelve edges join corners that differ in one place
        for j in range(3):
            if k[j]:
                continue
            m = tuple(1 if i == j else k[i] for i in range(3))
            if sum(k) == 0:
                continue              # the three edges at the origin are the vectors, drawn below
            if HIDDEN in (k, m):
                c.segment3(CORNER[k], CORNER[m], color="muted", width=0.6, dash="hidden")
            else:
                c.segment3(CORNER[k], CORNER[m], width=0.4)
    c.segment3(W, FOOT, color="accent", width=0.8, dash="densely dashed")
    c.label((W + FOOT) / 2, "2", pos="right", color="accent")
    c.label(0.3 * U + 0.7 * V, "6", pos="center", color="accent")
    for X, name, where in [(U, "u", "right"), (V, "v", "left"), (W, "w", "below left")]:
        c.arrow3((0, 0, 0), X, label=rf"\mathbf{{{name}}}", pos=where)
