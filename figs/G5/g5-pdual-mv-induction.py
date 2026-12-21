"""G5, Chapter 11, fig:pdual-mv-induction. The Mayer-Vietoris step of the proof of duality.

The open sets U and V are the ellipses with centres (-+0.9, 0) and half axes 1.6 and 1.1, drawn dashed since they
are open. The compact sets K and L are the ellipses with centres (-+0.6, 0) and half axes 1.0 and 0.7, shaded; K and
L overlap in the darker lens K cap L. The pieces z_1, z_2, z_3 of a cycle that represents the class over K cup L sit
at (-1.15, 0), (0, 0) and (1.15, 0). The program checks that K lies in U and L in V (by 240 points of each
boundary), that z_1 lies in U but not in L, that z_3 lies in V but not in K, and that z_2 lies in K cap L.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A = np.linspace(0, 2 * math.pi, 240, endpoint=False)


def ell(cx, ax, ay):
    return np.stack([cx + ax * np.cos(A), ay * np.sin(A)], axis=1)


def inside(p, cx, ax, ay):
    return ((p[0] - cx) / ax) ** 2 + (p[1] / ay) ** 2 < 1


U, V, K, L = (-0.9, 1.6, 1.1), (0.9, 1.6, 1.1), (-0.6, 1.0, 0.7), (0.6, 1.0, 0.7)


def clip(poly, e):
    """The points of the boundary poly of one ellipse that lie inside the ellipse e."""
    return [p for p in poly if inside(p, *e)]


assert all(inside(p, *U) for p in ell(*K)) and all(inside(p, *V) for p in ell(*L))
LENS = np.array(clip(ell(*K), L) + clip(ell(*L), K))
LENS = LENS[np.argsort(np.arctan2(LENS[:, 1], LENS[:, 0]))]
Z = {"z_1": (-1.15, 0.0), "z_2": (0.0, 0.0), "z_3": (1.15, 0.0)}
assert inside(Z["z_1"], *U) and not inside(Z["z_1"], *L)
assert inside(Z["z_3"], *V) and not inside(Z["z_3"], *K)
assert inside(Z["z_2"], *K) and inside(Z["z_2"], *L)

ALT = ("Two overlapping dashed ovals U on the left and V on the right. Inside U a shaded oval K, inside V a shaded "
       "oval L, and K and L overlap in a darker lens. Three labels z one, z two and z three sit in K outside L, in "
       "the lens, and in L outside K.")


@figure("g5-pdual-mv-induction", size=(FULL * 0.75, 1.8), alt=ALT)
def plot(c):
    c.region(ell(*K), color="accent", k=0.8, edge="accent", width=0.8)
    c.region(ell(*L), color="accent", k=0.8, edge="accent", width=0.8)
    c.region(LENS, color="accent", k=0.55)
    c.path(ell(*K), color="accent", width=0.8, closed=True)
    c.path(ell(*L), color="accent", width=0.8, closed=True)
    c.path(ell(*U), color="ink", width=0.8, dash="dashed", closed=True)
    c.path(ell(*V), color="ink", width=0.8, dash="dashed", closed=True)
    for name, p in Z.items():
        c.label(p, name, pos="center", size="footnotesize")
    c.label((-2.1, 0.95), "U", pos="center", size="footnotesize")
    c.label((2.1, 0.95), "V", pos="center", size="footnotesize")
    c.label((-1.3, -0.82), "K", pos="center", size="footnotesize", color="accent")
    c.label((1.3, -0.82), "L", pos="center", size="footnotesize", color="accent")
    c.view(-2.6, 2.6, -1.2, 1.2)
