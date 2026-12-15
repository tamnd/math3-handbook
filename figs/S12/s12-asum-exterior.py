"""S12, Chapter 2, fig:asum-exterior. The exterior angle d at C of the triangle ABC, between CA and the extension CD
of BC. (a) d = a + b. (b) Euclid's proof: the line CE is parallel to BA; the angle ACE is a (alternate angles,
transversal AC) and the angle ECD is b (corresponding angles, transversal BD).

Method: B = (0, 0), C = (3, 0), A = (1.1, 2.0), D = (4.3, 0), and E is on the ray from C in the direction of BA.
The code checks d = a + b, the alternate angle ACE = a and the corresponding angle ECD = b.
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_asum import angle_at, direction, kid, mark, par_marks, polar  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

B, C, A, D = np.array((0.0, 0.0)), np.array((3.0, 0.0)), np.array((1.1, 2.0)), np.array((4.3, 0.0))
E = polar(C, 2.0, direction(B, A))
a, b, d = angle_at(A, B, C), angle_at(B, A, C), angle_at(C, A, D)
assert abs(d - (a + b)) < 1e-9
assert abs(angle_at(C, A, E) - a) < 1e-9 and abs(angle_at(C, E, D) - b) < 1e-9


@figure("s12-asum-exterior", size=(WIDE, 1.9), panels=2, share=True, alt="Two copies of a triangle ABC with the side BC extended beyond C to D. In the first, the angles a at A, b at B, c at C and the exterior angle d at C are marked. In the second, a line CE parallel to BA cuts the exterior angle into a part a next to CA and a part b next to CD.")
def asum_exterior(p, q):
    for c in (p, q):
        kid(c)
        c.polygon([A, B, C], color="ink", width=1.3)
        c.segment(C, D, color="ink", width=1.0)
        mark(c, A, direction(A, B), direction(A, C), label="a", r=14)
        mark(c, B, 0, direction(B, A), label="b", r=14)
        c.point(A, "A", pos="above")
        c.point(B, "B", pos="below left")
        c.point(C, "C", pos="below")
        c.point(D, "D", pos="below")
    mark(p, C, direction(C, A), 180, label="c", r=12, color="ink")
    mark(p, C, 0, direction(C, A), label="d", r=16)
    q.segment(C, E, color="muted", width=1.0, dash="dashed")
    q.point(E, "E", pos="above")
    par_marks(q, (B + A) / 2, direction(B, A))
    par_marks(q, (C + E) / 2, direction(B, A))
    mark(q, C, 0, direction(C, E), label="b", r=16)
    mark(q, C, direction(C, E), direction(C, A), label="a", r=16)
