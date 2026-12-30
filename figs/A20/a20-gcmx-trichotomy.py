"""A20, Chapter 1, fig:gcmx-trichotomy. The Perron root r of N = 2I - A for the matrices of size two with a_12 = -a and
a_21 = -b, for ab = 1, ..., 9, on a line with the point 2. The program computes r as the largest eigenvalue of N and
checks that it is sqrt(ab), that r < 2 exactly for ab <= 3, and that r = 2 exactly for ab = 4."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

import numpy as np  # noqa: E402

ROOTS = {}
for ab in range(1, 10):
    a = 1
    b = ab
    r = max(np.linalg.eigvals(np.array([[0.0, a], [b, 0.0]])).real)
    assert abs(r - ab ** 0.5) < 1e-12
    ROOTS[ab] = r
assert [k for k, r in ROOTS.items() if r < 2 - 1e-9] == [1, 2, 3]
assert [k for k, r in ROOTS.items() if abs(r - 2) < 1e-9] == [4]

ALT = ("A number line from 0 to 3.2 with ticks at 0, 1, 2 and 3. Nine dots sit at the square roots of 1 to 9, each "
       "labelled with the product ab above it. The dot at 2, for ab = 4, is in color."
       " The words finite, affine and indefinite are written above the parts left of 2, at 2, and right of 2.")


@figure("a20-gcmx-trichotomy", size=(FULL, 1.15), alt=ALT)
def draw(c):
    c.view(-0.5, 3.65, -0.6, 0.8)
    c.number_line(0, 3.2, step=1, labels=True, size="footnotesize")
    for ab, r in ROOTS.items():
        on = ab == 4
        c.point((r, 0), r=2.3, color="accent" if on else "ink")
        c.label((r, 0.24), str(ab), pos="center", size="scriptsize")
    c.text((-0.22, 0.24), "ab =", pos="center", size="scriptsize", math=True)
    c.text((1.0, 0.62), "finite", size="footnotesize")
    c.text((2.0, 0.62), "affine", size="footnotesize", color="accent")
    c.text((2.75, 0.62), "indefinite", size="footnotesize")
