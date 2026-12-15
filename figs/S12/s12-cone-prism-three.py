"""S12, Chapter 12, fig:cone-prism-three. A triangular prism cut into three pyramids with triangular bases.
(a) The prism ABCA'B'C' with the cuts along A'B, A'C and B'C. (b) The three pyramids pulled apart:
ABCA' (with the base ABC and the apex A'), BCA'B' and CA'B'C' (with the base A'B'C' and the apex C).

Method: s12kit_cone.solid() for the prism and for each pyramid of four triangles; the pyramids are moved apart on
the page only. The code checks that the three pyramids fill the prism: their volumes, from the triple product,
add up to the volume of the prism, and each is one third of it.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cone import ACCENT, GLASS, GREY, proj, solid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

H = 2.6
P = {"A": (0.0, 0.0, 0.0), "B": (2.4, 0.0, 0.0), "C": (1.8, 1.6, 0.0)}
P.update({k + "'": (x, y, z + H) for k, (x, y, z) in list(P.items())})
P = {k: np.array(v) for k, v in P.items()}
TETRA = [["A", "B", "C", "A'"], ["B", "C", "A'", "B'"], ["C", "A'", "B'", "C'"]]
TFACES = [[0, 1, 2], [0, 1, 3], [1, 2, 3], [0, 2, 3]]


def vol(names):
    a, b, c, d = (P[n] for n in names)
    return abs(np.dot(b - a, np.cross(c - a, d - a))) / 6


BASE = 0.5 * abs(np.cross(P["B"] - P["A"], P["C"] - P["A"])[2])
assert abs(sum(vol(t) for t in TETRA) - BASE * H) < 1e-9
assert all(abs(vol(t) - BASE * H / 3) < 1e-9 for t in TETRA)
SPOT = {"A": "below left", "B": "below right", "C": "right", "A'": "above left", "B'": "below left",
        "C'": "above right"}
OFF = [(4.3, -0.5), (7.0, -0.1), (9.7, 0.3)]


@figure("s12-cone-prism-three", size=(FULL, 2.3), alt="(a) A triangular prism with the corners A, B, C at the bottom and A', B', C' at the top, cut along three diagonals of its side faces. (b) The three pyramids pulled apart: ABCA', BCA'B' and CA'B'C'.")
def prism_three(c):
    names = ["A", "B", "C", "A'", "B'", "C'"]
    solid(c, [P[n] for n in names], [[0, 1, 2], [3, 4, 5], [0, 1, 4, 3], [1, 2, 5, 4], [2, 0, 3, 5]], colors=GLASS)
    c.segment(proj(P["A'"]), proj(P["B"]), width=0.6)
    c.segment(proj(P["B'"]), proj(P["C"]), width=0.6)
    c.segment(proj(P["A'"]), proj(P["C"]), color="muted", width=0.5, dash="dashed")
    for n in names:
        c.label(proj(P[n]), n, pos=SPOT[n])
    c.label((1.4, -1.0), "(a)", pos="center", math=False)
    for t, o, colors in zip(TETRA, OFF, (ACCENT, GREY, ACCENT)):
        page = solid(c, [P[n] for n in t], TFACES, colors=colors, o=o)
        for n, q in zip(t, page):
            c.label(q, n, pos=SPOT[n], size="small")
    c.label((7.0 + 1.2, -1.0), "(b)", pos="center", math=False)
