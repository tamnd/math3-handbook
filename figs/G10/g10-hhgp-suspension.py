"""G10, Chapter 1, fig:hhgp-suspension. The reduced suspension of the circle, as in def:hhgp-reduced-suspension.

Left: the cylinder I x S^1 in an orthographic view, with t along the horizontal axis. The collapsed set is the two end
circles 0 x S^1 and 1 x S^1 and the segment I x {x_0} (first series colour). Parts behind the surface are dashed.
Right: Sigma S^1, a sphere, with the image of the collapsed set as its base point. The program computes which parts of
the circles face the eye and checks that the segment lies on the visible side.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

D = np.array([-0.45, -1.0, 0.35])
D = D / np.linalg.norm(D)                       # toward the eye
RIGHT = np.cross([0.0, 0.0, 1.0], D)
RIGHT = RIGHT / np.linalg.norm(RIGHT)
UP = np.cross(D, RIGHT)
assert abs(RIGHT @ D) < 1e-12 and UP[2] > 0
L, R = 2.4, 0.6                                 # the length and the radius of the cylinder
PHI = np.linspace(0, 2 * math.pi, 361)


def proj(p):
    return np.stack([p @ RIGHT, p @ UP], axis=-1)


def circle(t):
    return np.stack([np.full_like(PHI, t), R * np.cos(PHI), R * np.sin(PHI)], axis=1)


NORMAL = np.stack([np.zeros_like(PHI), np.cos(PHI), np.sin(PHI)], axis=1)
SEEN = NORMAL @ D > 0                           # the side of the tube that faces the eye
assert D[0] < 0                                 # the eye sees the end disc at t = 0, so that circle is all visible
PHI0 = math.radians(215)                       # the base point x_0 of S^1
N0 = np.array([0.0, math.cos(PHI0), math.sin(PHI0)])
assert N0 @ D > 0                               # the segment I x {x_0} is on the visible side
X0 = np.array([0.0, R * math.cos(PHI0), R * math.sin(PHI0)])


def runs(mask):
    """The index ranges of the runs of True in a cyclic mask."""
    out, start = [], None
    for i, v in enumerate(mask):
        if v and start is None:
            start = i
        if not v and start is not None:
            out.append((start, i))
            start = None
    if start is not None:
        out.append((start, len(mask)))
    return out


# the outline of the tube: the two lines where the normal is orthogonal to the eye direction
SIL = [math.atan2(-D[1], D[2]) + k * math.pi for k in (0, 1)]
for s in SIL:
    assert abs(np.array([0, math.cos(s), math.sin(s)]) @ D) < 1e-12

ALT = ("Two pictures. Left: a horizontal cylinder. Its two end circles, labelled t equal to zero and t equal to one, and "
       "one line along the cylinder, labelled I times x zero, are drawn in colour; the far half of the right end "
       "circle is dashed. Right: a sphere with a dashed back half of its equator and a coloured dot at the top, the "
       "base point, into which the coloured set of the cylinder is collapsed.")


@figure("g10-hhgp-suspension", size=(FULL * 0.85, 1.8), panels=2, share=False, ratios=[1.6, 1], alt=ALT)
def plot(a, b):
    for s in SIL:
        p = np.array([[0, R * math.cos(s), R * math.sin(s)], [L, R * math.cos(s), R * math.sin(s)]])
        a.path(proj(p), color="ink", width=1.0)
    a.path(proj(circle(0.0)), color="series1", width=1.4)
    c1 = proj(circle(L))
    for i, j in runs(SEEN):
        a.path(c1[i:j + 1] if j < len(c1) else c1[i:j], color="series1", width=1.4)
    for i, j in runs(~SEEN):
        a.path(c1[i:j + 1] if j < len(c1) else c1[i:j], color="series1", width=1.0, dash="dashed")
    seg = proj(np.array([X0, X0 + [L, 0, 0]]))
    a.path(seg, color="series1", width=1.4)
    a.point(tuple(seg[0]), color="series1", r=1.8)
    a.label(tuple((seg[0] + seg[1]) / 2), r"I \times \{x_0\}", pos="above", gap=3)
    lo0 = proj(circle(0.0))[:, 1].min()
    hi0 = proj(circle(0.0))
    a.label((hi0[:, 0].min(), hi0[:, 1].max()), "t = 0", pos="above left", gap=2)
    a.label((c1[:, 0].max(), c1[:, 1].max()), "t = 1", pos="above right", gap=2)
    pts = np.vstack([proj(circle(0.0)), c1])
    a.view(pts[:, 0].min() - 0.5, pts[:, 0].max() + 0.5, lo0 - 0.45, pts[:, 1].max() + 0.4)

    el = math.radians(32)
    b.circle((0, 0), 1.0, color="ink", width=1.0)
    th = np.linspace(0, math.pi, 121)
    b.path(np.stack([np.cos(th), -math.sin(el) * np.sin(th)], axis=1), color="ink", width=0.8)
    b.path(np.stack([np.cos(th), math.sin(el) * np.sin(th)], axis=1), color="ink", width=0.6, dash="dashed")
    pole = (0.0, math.cos(el))
    assert math.hypot(*pole) < 0.9   # the dot stays clear of the outline
    b.point(pole, color="series1", r=2.4)
    b.label((1.0, 0.0), r"\Sigma S^1", pos="right", gap=4)
    b.view(-1.15, 1.9, -1.15, 1.2)
