"""S7, Chapter 11, fig:nets-parts. The parts of a solid: a cube with its front face shaded (a face), its front right
edge drawn thick (an edge) and its top right front corner marked with a dot (a vertex). The three edges at the back
are dashed.

Method: the cube is drawn by solid() of s7_nets, which fills the faces that the reader sees and dashes the edges
behind. The asserts check that a cube has 6 faces, 8 vertices and 12 edges, that 3 faces are seen, and that 3
edges are hidden.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_nets import LIGHT, SHADE, box, counts, edges_of, kid, proj, solid  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

A = 3
VERTS, FACES = box(A, A, A)
assert counts(VERTS, FACES) == (6, 8, 12)


@figure("s7-nets-parts", size=(HALF, 1.9), alt="A cube in a slanted view. The front face is shaded and has the word face. The right front edge is thick and has the word edge. The top right front corner has a dot and the word vertex. Three edges at the back are dashed.")
def nets_parts(c):
    kid(c)
    seen = solid(c, VERTS, FACES, fills=[SHADE, LIGHT, LIGHT, LIGHT, LIGHT, LIGHT])
    assert sum(seen) == 3
    hidden = [e for e, fs in edges_of(FACES).items() if not any(seen[k] for k in fs)]
    assert len(hidden) == 3
    c.segment(proj((A, 0, 0)), proj((A, A, 0)), width=2.4)
    c.point(proj((A, A, 0)), r=2.6)
    c.text(proj((2.0, 1.9, 0)), "face")
    c.arrow((A + 2.6, 0.9), (A + 0.12, 1.2), width=0.6)
    c.text((A + 2.6, 0.9), "edge", pos="right")
    c.arrow((A + 0.2, A + 2.4), (A + 0.06, A + 0.15), width=0.6)
    c.text((A + 0.2, A + 2.4), "vertex", pos="above")
