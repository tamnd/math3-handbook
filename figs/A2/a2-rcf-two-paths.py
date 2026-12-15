"""A2, Chapter 7, fig:rcf-two-paths. Two paths from a matrix A with split chi_A to its Jordan form.

Left, the path of Chapter 6: the generalized eigenspaces, then the ranks of (A - lambda I)^k. Right, the path of
Chapter 7: the Smith form of xI - A, the invariant factors, the elementary divisors. Both end at the same box. The
method: the program checks both paths on A = J_2(2) + J_1(2) of ex:rcf-smith-jordan. The ranks of (A - 2I)^k give
the block sizes 2 and 1, and the elementary divisors (x - 2), (x - 2)^2 give the same sizes.
"""

import numpy as np

from mhb.figlib import WIDE, figure

A = np.array([[2, 1, 0], [0, 2, 0], [0, 0, 2]])
N = A - 2 * np.eye(3, dtype=int)
r = [3] + [int(np.linalg.matrix_rank(np.linalg.matrix_power(N, k))) for k in (1, 2, 3)]
blocks = {k: r[k - 1] - 2 * r[k] + (r[k + 1] if k + 1 < len(r) else 0) for k in (1, 2)}
assert r == [3, 1, 0, 0] and blocks == {1: 1, 2: 1}
ELEM = [1, 2]                                   # exponents of x - 2 in the invariant factors x - 2, (x - 2)^2
assert sorted(k for k, m in blocks.items() for _ in range(m)) == ELEM

ALT = ("A diagram of boxes. At the top, a box: A, with chi A split. Two paths go down to one box at the bottom: the "
       "Jordan form. The left path, labelled Chapter 6, passes through boxes for the generalized eigenspaces and the "
       "ranks of A minus lambda I to the k. The right path, labelled Chapter 7, passes through boxes for the Smith "
       "form of x I minus A, the invariant factors, and the elementary divisors.")

BW, BH = 2.0, 0.42


def box(c, x, y, words, color="ink"):
    c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.08, color=color, width=0.6)
    c.text((x, y), words, size="footnotesize", color=color)


@figure("a2-rcf-two-paths", size=(WIDE, 2.9), alt=ALT)
def two_paths(c):
    top, bottom = (0, 0), (0, -2.8)
    left = [(-1.3, -0.95, r"generalized eigenspaces"), (-1.3, -1.85, r"ranks of $(A - \lambda I)^k$")]
    right = [(1.3, -0.7, r"Smith form of $xI - A$"), (1.3, -1.4, r"invariant factors"),
             (1.3, -2.1, r"elementary divisors")]
    box(c, *top, r"$A$, with $\chi_A$ split", color="accent")
    box(c, *bottom, r"Jordan form", color="accent")
    for path in (left, right):
        for x, y, w in path:
            box(c, x, y, w)
        pts = [top] + [(x, y) for x, y, _ in path] + [bottom]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            c.arrow((x0 + (x1 - x0) * 0.1, y0 - BH / 2), (x1 - (x1 - x0) * 0.1, y1 + BH / 2), color="muted")
    c.text((-2.35, -1.4), "Chapter 6", pos="left", size="scriptsize", color="muted")
    c.text((2.35, -1.4), "Chapter 7", pos="right", size="scriptsize", color="muted")
