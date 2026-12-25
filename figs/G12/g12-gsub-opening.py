"""G12, Chapter 3, fig:gsub-opening.

Two lines through (0, 0) on the torus R^2/Z^2, in the unit square. (a) Slope 2/3, which closes after t = 3. (b) Slope
sqrt 2 for 0 <= t <= 29, with the points of the left side at the times 5, 12 and 29.

The program checks the length sqrt 13 of the first line, that it ends at a lattice point, that the second line is at no
lattice point at the times 1 to 29, and the three heights.
"""

import math

import numpy as np

from g12gsubkit import pieces, square
from mhb.figlib import FULL, figure

R2 = math.sqrt(2)
A = pieces(2 / 3, 0, 3)
B = pieces(R2, 0, 29)
assert math.isclose(sum(np.linalg.norm(q - p) for p, q in A), math.sqrt(13), abs_tol=1e-9)
assert math.isclose(sum(np.linalg.norm(q - p) for p, q in B), 29 * math.sqrt(3), abs_tol=1e-9)
for (_, q), (p, _) in zip(A, A[1:] + A[:1]):
    assert np.allclose((q - p) - np.round(q - p), 0, atol=1e-9)
H = {n: n * R2 - round(n * R2) for n in range(1, 30)}
assert min(abs(h) for h in H.values()) > 0.012
for n, h in ((5, 0.0711), (12, -0.0294), (29, 0.0122)):
    assert math.isclose(H[n], h, abs_tol=6e-5)
ALT = ("Two squares. The left one has four parallel segments of slope 2/3. The right one is filled with many "
       "parallel steep segments. Three points on its left side are marked: 29 and 5 near the lower corner, and 12 "
       "near the upper corner.")


@figure("g12-gsub-opening", size=(FULL, 2.45), panels=2, alt=ALT)
def opening(l, r):
    for ax in (l, r):
        square(ax)
    for p, q in A:
        l.path([p, q], color="accent", width=1.3)
    l.point((0, 0), "(0, 0)", pos="below", gap=4)
    for p, q in B:
        r.path([p, q], color="accent", width=0.5)
    for n, pos in ((5, "above left"), (12, "left"), (29, "below left")):
        r.point((0, H[n] % 1), f"n = {n}", pos=pos, gap=3)
    l.caption, r.caption = r"slope $2/3$", r"slope $\sqrt 2$"
