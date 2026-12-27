"""S12, Chapter 11, fig:cyl-parts. The parts of a prism. (a) An upright triangular prism: the two ends are the same
triangle, the base B, and the height h is the distance between the ends. (b) A prism with the shape of a house that
lies on its side: its base is the end of the house, and its height is the length of the house.

Method: s12kit_cyl.prism() draws each solid from its base polygon and the slide from the base to the top. The code
checks that the two ends of each prism have the same area, and that the slide is perpendicular to the base, so that
the height is the length of the slide.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_cyl import dim, poly_area, prism  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

TRI = [(0.0, 0.0, 0.0), (2.6, 0.0, 0.0), (0.8, 1.8, 0.0)]
UP = (0.0, 0.0, 2.2)
HOUSE = [(0.0, 0.0, 0.0), (2.0, 0.0, 0.0), (2.0, 0.0, 1.4), (1.0, 0.0, 2.2), (0.0, 0.0, 1.4)]
ALONG = (0.0, 3.0, 0.0)
for base, s in ((TRI, UP), (HOUSE, ALONG)):
    top = [tuple(np.add(p, s)) for p in base]
    assert abs(poly_area(base) - poly_area(top)) < 1e-12
    n = np.cross(np.subtract(base[1], base[0]), np.subtract(base[2], base[0]))
    assert abs(np.linalg.norm(np.cross(n, s))) < 1e-12


@figure("s12-cyl-parts", size=(WIDE, 2.0), panels=2, share=False, alt="Two prisms. The first stands upright. Its two ends are equal triangles, the top one is marked B, and its right edge is marked with the height h. The second has the shape of a house; as a prism it lies on its side. Its front end, a pentagon, is marked B, and its length is marked h.")
def parts(a, b):
    lo, hi = prism(a, TRI, UP)
    a.label(sum(hi) / 3, "B", pos="center")
    p, q = (2.6, 0.0, 0.0), (2.6, 0.0, 2.2)
    dim(a, p, q, "h", pos="right", math=True)
    a.caption = "an upright prism"
    lo, hi = prism(b, HOUSE, ALONG)
    b.label(sum(lo) / 5, "B", pos="center")
    dim(b, (2.0, 0.0, 0.0), (2.0, 3.0, 0.0), "h", pos="below right", math=True)
    b.caption = "a prism on its side"
