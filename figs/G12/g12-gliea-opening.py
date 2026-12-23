"""G12, Chapter 1, fig:gliea-opening.

A box with its center at 0 after the turns by t about x, by t about y, by -t about x and by -t about y, with the axes
fixed in the room. (a) t = 90 degrees. (b) t = 0.4 radian. The dashed box is the first position. The dark face is the
end of the box that looks along x at first.

The program checks the angle 4 arcsin(sin(t/2)^2) of the product: 120 degrees and 9.05 degrees. For 90 degrees it checks
the images of the basis vectors, and for 0.4 it checks that the axis is within 25 degrees of the vertical axis.
"""

import math

import numpy as np

from g12glieakit import angle, four_turns
from mhb.figlib import FULL, figure

HALF = np.array([1.0, 0.6, 0.35])
QUARTER, SMALL = four_turns(math.pi / 2), four_turns(0.4)
assert np.allclose(QUARTER, [[0, 0, -1], [-1, 0, 0], [0, 1, 0]])
for t, m, deg in ((math.pi / 2, QUARTER, 120.0), (0.4, SMALL, 9.048)):
    assert abs(math.degrees(angle(m)) - deg) < 1e-3
    assert abs(4 * math.asin(math.sin(t / 2) ** 2) - angle(m)) < 1e-9
axis = np.array([SMALL[2, 1] - SMALL[1, 2], SMALL[0, 2] - SMALL[2, 0], SMALL[1, 0] - SMALL[0, 1]])
axis /= np.linalg.norm(axis)
assert axis[2] < -math.cos(math.radians(25))
ALT = ("Two pictures of a box in space with three axes. The first position is dashed. On the left the solid box stands "
       "in another direction, with its long side along y. On the right the solid box is turned by a few degrees.")


def corners(m):
    return {s: m @ (HALF * np.array(s)) for s in [(a, b, c) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]}


def edges():
    out = []
    for a in (-1, 1):
        for b in (-1, 1):
            out += [((-1, a, b), (1, a, b)), ((a, -1, b), (a, 1, b)), ((a, b, -1), (a, b, 1))]
    return out


def faces():
    ring = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for k in range(3):
        for s in (-1, 1):
            yield k, s, [tuple(np.insert(np.array(r), k, s)) for r in ring]


def scene(ax, m):
    p, q = corners(m), corners(np.eye(3))
    for k, s, f in faces():
        dark = (k, s) == (0, 1)
        ax.polygon3([p[tuple(int(x) for x in v)] for v in f], fill="accent", k=0.35 if dark else 0.85,
                    opacity=0.9, edge=None)
    for a, b in edges():
        ax.segment3(p[a], p[b], color="ink", width=0.8)
        ax.segment3(q[a], q[b], color="muted", width=0.5, dash="dashed")
    for e, name, pos, length in (((1, 0, 0), "x", "below", 1.75), ((0, 1, 0), "y", "right", 1.9),
                                 ((0, 0, 1), "z", "above", 1.25)):
        ax.arrow3((0, 0, 0), length * np.array(e, float), color="ink", width=0.5, label=name, pos=pos)


@figure("g12-gliea-opening", size=(FULL, 2.3), panels=2, view=(-55, 24), alt=ALT)
def opening(a, b):
    scene(a, QUARTER)
    scene(b, SMALL)
    a.caption = r"$t = 90^\circ$"
    b.caption = r"$t = 0.4$"
