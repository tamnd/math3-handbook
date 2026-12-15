"""S12, Chapter 12, fig:cone-cube-three. Three pyramids make a cube. (a) A cube with the side a and its corner V. The
lines from V to the other corners of the three far faces cut the cube into three pyramids. (b) The three pyramids
set side by side. Each has the apex V, a face of the cube as its base, and the height a.

Method: the cube is [0, a]^3 with V = (a, 0, 0). The three faces that do not hold V are x = 0, y = a and z = a; each
pyramid is s12kit_cone.pyramid() on one of them, moved to the right on the page only. The code checks
that the three pyramids are copies of each other (the same edge lengths) and that their volumes a^3/3 add up to a^3.
"""

import itertools
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cone import ACCENT, GLASS, GREY, proj, pyramid, solid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

A = 2.0
V = np.array([A, 0.0, 0.0])
FACES = {
    "left": [(0, 0, 0), (0, A, 0), (0, A, A), (0, 0, A)],
    "back": [(0, A, 0), (A, A, 0), (A, A, A), (0, A, A)],
    "top": [(0, 0, A), (A, 0, A), (A, A, A), (0, A, A)],
}
OFF = {"left": (3.6, 0.0), "back": (6.5, 0.0), "top": (9.4, 0.0)}


def lengths(base):
    pts = [np.asarray(p, float) for p in base] + [V]
    return sorted(round(float(np.linalg.norm(p - q)), 9) for p, q in itertools.combinations(pts, 2))


assert lengths(FACES["left"]) == lengths(FACES["back"]) == lengths(FACES["top"])
assert abs(3 * (A * A * A / 3) - A ** 3) < 1e-12
CUBE = [(x, y, z) for z in (0, A) for y in (0, A) for x in (0, A)]
CUBE_FACES = [[0, 1, 3, 2], [4, 5, 7, 6], [0, 1, 5, 4], [2, 3, 7, 6], [0, 2, 6, 4], [1, 3, 7, 5]]


@figure("s12-cone-cube-three", size=(FULL, 2.3), alt="(a) A cube with one corner V marked, and lines from V to the corners of the three faces that do not touch V. (b) The three pyramids of the cube side by side. They have the same shape. Each has its apex at V and one face of the cube as its base.")
def cube_three(c):
    solid(c, CUBE, CUBE_FACES, colors=GLASS)
    for p in [(0, A, A), (0, 0, A), (A, A, A), (0, A, 0)]:
        q = proj(p)
        hidden = p in ((0, A, 0), (0, A, A))
        c.segment(proj(V), q, color="muted" if hidden else "ink", width=0.5, dash="dashed" if hidden else "solid")
    c.point(proj(V), "V", pos="below right")
    c.label((proj((0, 0, 0)) + proj(V)) / 2, "a", pos="below")
    c.label((0.9, -1.4), "(a)", pos="center", math=False)
    for name, colors in (("left", ACCENT), ("back", GREY), ("top", ACCENT)):
        _, ap = pyramid(c, FACES[name], V, colors=colors, o=OFF[name])
        c.point(ap, "V", pos="below right", size="small")
    c.label((OFF["back"][0] + 0.9, -1.4), "(b)", pos="center", math=False)
