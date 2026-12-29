"""G26, Chapter 7, fig:alfe-cut-cube. The cube Q and the cube L with the corner at 0 cut off.

Q = [0, 1]^3 and L = {x in Q : x_1 + x_2 + x_3 >= c} with c = 0.6. The new facet of L is the triangle with the
vertices c e_1, c e_2 and c e_3, with the outer normal -(1, 1, 1)/sqrt(3), which lies in the normal cone of the
vertex 0 of Q. To show the cut corner in front, the picture draws each point p at (1, 1, 1) - p; this is a symmetry
of the cube. The program checks vol(L) = 1 - c^3/6 with the faces of L and the divergence theorem, and that the
polynomial (a + b)^3 - c^3 b^3 / 6 has the coefficients 3 and 3 of a^2 b and a b^2, so V(Q, Q, L) = V(Q, L, L) = 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

C = 0.6


def faces_L(c):
    """The facets of L as lists of vertices, each in counterclockwise order seen from outside."""
    f = []
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3

        def pt(xi, xj, xk):
            p = [0.0, 0.0, 0.0]
            p[i], p[j], p[k] = xi, xj, xk
            return tuple(p)

        f.append([pt(1, 0, 0), pt(1, 1, 0), pt(1, 1, 1), pt(1, 0, 1)])
        f.append([pt(0, c, 0), pt(0, 0, c), pt(0, 0, 1), pt(0, 1, 1), pt(0, 1, 0)])
    f.append([(c, 0, 0), (0, 0, c), (0, c, 0)])
    return f


def volume(faces):
    """The divergence theorem: vol = (1/3) sum over faces of <x, n> area, with n area from the cross products."""
    v = 0.0
    for face in faces:
        p = np.array(face)
        a = sum(np.cross(p[t], p[(t + 1) % len(p)]) for t in range(len(p))) / 2
        v += p[0] @ a / 3
    return v


assert math.isclose(abs(volume(faces_L(C))), 1 - C ** 3 / 6)
for a_, b_ in [(1.0, 0.0), (0.3, 0.7), (2.0, 1.5)]:
    poly = (a_ + b_) ** 3 - C ** 3 * b_ ** 3 / 6
    split = a_ ** 3 + 3 * a_ ** 2 * b_ * 1 + 3 * a_ * b_ ** 2 * 1 + b_ ** 3 * (1 - C ** 3 / 6)
    assert math.isclose(poly, split)


def flip(p):
    return tuple(1.0 - x for x in p)


CUBE = [[(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)], [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)],
        [(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)], [(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)],
        [(0, 0, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1)], [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)]]
TRI = [(C, 0, 0), (0, C, 0), (0, 0, C)]
CENTER = tuple(C / 3 for _ in range(3))

ALT = ("Two panels, each a cube seen from above and in front. Left: the unit cube Q with its front top corner marked "
       "0. Right: the same cube with this corner cut off by a plane; the cut is a shaded triangle, the removed corner "
       "is drawn with dashed edges, and an arrow from the triangle points out of it toward the removed corner.")


@figure("g26-alfe-cut-cube", size=(FULL, 2.4), panels=2, share=True, view=(18.0, 14.0), alt=ALT)
def cutcube(a, b):
    for f in CUBE:
        a.polygon3([flip(p) for p in f], fill="light", k=0.7, opacity=0.5, edge="ink", width=0.7)
    a.point(flip((0, 0, 0)), "0", pos="right")
    a.label(flip((0.5, 1.0, 0.5)), "Q", pos="left")
    for f in faces_L(C)[:-1]:
        b.polygon3([flip(p) for p in f], fill="light", k=0.7, opacity=0.5, edge="ink", width=0.7)
    b.polygon3([flip(p) for p in TRI], fill="accent", k=0.6, opacity=0.8, edge="accent", width=0.9)
    for p in TRI:
        b.segment3(flip(p), flip((0, 0, 0)), color="muted", width=0.6, dash="dashed")
    b.point(flip((0, 0, 0)), "0", pos="below right", hollow=True)
    tip = tuple(x - 1.0 / math.sqrt(3) for x in CENTER)
    b.arrow3(flip(CENTER), flip(tip), color="accent", label="u", pos="above")
    b.label(flip((0.5, 1.0, 0.5)), "L", pos="left")
