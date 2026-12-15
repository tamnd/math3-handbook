"""S7, Chapter 11, fig:nets-solids. Four solids with flat faces, with the edges at the back dashed. (a) A triangular
prism. (b) A hexagonal prism. (c) A square pyramid. (d) A triangular pyramid.

Method: each solid is built from its corners and faces by s7_nets and drawn by solid(). The asserts check the counts
of faces, vertices and edges in the table of the first section, the rule for a prism (n + 2, 2n, 3n), the rule for a
pyramid (n + 1, n + 1, 2n) and Euler's formula faces + vertices - edges = 2.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_nets import counts, kid, prism, pyramid, solid  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

TRI = prism([(0, 0), (4, 0), (2, 3)], 5)
HEX = prism([(1.6 + 1.6 * math.cos(math.radians(60 * k)), 1.6 * math.sin(math.radians(60 * k)) + 1.4) for k in range(6)], 4)
SQP = pyramid([(0, 0), (4, 0), (4, 4), (0, 4)], (2, 3.6, 2))
TRP = pyramid([(0, 0), (4, 0), (1.6, 3.2)], (1.9, 3.6, 1.0))

assert counts(*TRI) == (5, 6, 9) == (3 + 2, 2 * 3, 3 * 3)
assert counts(*HEX) == (8, 12, 18) == (6 + 2, 2 * 6, 3 * 6)
assert counts(*SQP) == (5, 5, 8) == (4 + 1, 4 + 1, 2 * 4)
assert counts(*TRP) == (4, 4, 6) == (3 + 1, 3 + 1, 2 * 3)
for s in (TRI, HEX, SQP, TRP):
    f, v, e = counts(*s)
    assert f + v - e == 2


@figure("s7-nets-solids", size=(FULL, 1.45), panels=4, ratios=(5.3, 5.0, 5.2, 4.8), share=True, alt="Four solids in a slanted view with dashed back edges: a triangular prism, a hexagonal prism, a square pyramid and a triangular pyramid.")
def nets_solids(a, b, c, d):
    for p, s, cap in ((a, TRI, "a triangular prism"), (b, HEX, "a hexagonal prism"), (c, SQP, "a square pyramid"), (d, TRP, "a triangular pyramid")):
        kid(p)
        solid(p, *s)
        p.caption = cap
