"""N20, Chapter 6, fig:fper-union. The boundaries of the union and of the intersection of two sets.

(a) The square E = [-1.6, 0.2] x [-0.9, 0.9] and the disc F with the center (0.7, 0) and the radius 1. The program checks that the
lengths of the boundaries of the union and of the intersection have the sum P(E) + P(F). (b) Two squares with a common side.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

X0, X1, H, CX = -1.6, 0.2, 0.9, 0.7
CUT = math.acos((CX - X1) / 1.0)
S = math.sin(CUT)
assert S < H and CX - 1 > X0
OUT = np.linspace(-math.pi + CUT, math.pi - CUT, 121)
INN = np.linspace(math.pi - CUT, math.pi + CUT, 61)


def arc(t):
    return np.stack([CX + np.cos(t), np.sin(t)], axis=1)


UNION = np.vstack([[(X1, -H)], arc(OUT), [(X1, H), (X0, H), (X0, -H)]])
INTER = arc(INN)


def length(p):
    q = np.vstack([p, p[:1]])
    return np.linalg.norm(np.diff(q, axis=0), axis=1).sum()


square, disc = 2 * (X1 - X0) + 4 * H, 2 * math.pi
assert abs(length(UNION) + length(INTER) - square - disc) < 2e-3
ALT = ("In (a) a square E and a disc F overlap. A thick outer line goes around both, and a thinner dark line goes around the common "
       "part. In (b) two squares have one side in common. The thick line goes around both, and the common side is dashed.")


@figure("n20-fper-union", size=(FULL * 0.95, 1.95), panels=2, share=True, ratios=(1.1, 1), alt=ALT)
def draw(a, b):
    a.path(UNION, closed=True, color=None, width=0, fill=tint("accent", 0.88), layer=1)
    a.path(INTER, closed=True, color=None, width=0, fill=tint("accent", 0.65), layer=1)
    a.path(INTER, closed=True, color="ink", width=0.9)
    a.path(UNION, closed=True, color="accent", width=1.7)
    a.label((-0.95, 0), r"E \setminus F", pos="center")
    a.label((0.95, 0), r"F \setminus E", pos="center")
    a.label((-0.05, 0), r"E \cap F", pos="center")
    b.path([(-1.5, -0.75), (1.5, -0.75), (1.5, 0.75), (-1.5, 0.75)], closed=True, color="accent", width=1.7,
           fill=tint("accent", 0.88), layer=1)
    b.segment((0, -0.75), (0, 0.75), color="ink", width=0.9, dash="dashed")
    b.label((-0.75, 0), "E", pos="center")
    b.label((0.75, 0), "F", pos="center")
