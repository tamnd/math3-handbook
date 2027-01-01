"""A11, Chapter 1, fig:agsc-frobenius. The tower of Frobenius kernels G_(1), G_(2), G_(3) inside G, around e.

O(GL_n,(r)) has the basis of the monomials in the n^2 entries x_ij - delta_ij with all exponents below p^r. The
program counts these monomials for small p, n, r and checks that there are p^(r n^2) of them. The horizontal half
axis of the oval of G_(r) grows with r, as the logarithm of the dimension does.
"""

import itertools
import math

from mhb.figlib import FULL, figure

for p, n, r in ((2, 1, 1), (2, 1, 3), (3, 1, 2), (2, 2, 1), (3, 2, 1)):
    count = sum(1 for _ in itertools.product(range(p ** r), repeat=n * n))
    assert count == p ** (r * n * n)

ALT = ("A large rounded rectangle labelled G. Inside it are three nested ovals around one black dot labelled e. The "
       "smallest oval is labelled G_(1), the middle one G_(2), and the largest one G_(3).")

# half axes of the ovals: a grows as log(p^(r n^2)) = r n^2 log p, scaled to the picture
A = [0.55 + 0.6 * (r - 1) for r in (1, 2, 3)]
B = [0.38 + 0.3 * (r - 1) for r in (1, 2, 3)]
assert all(math.isclose(A[i + 1] - A[i], A[1] - A[0]) for i in range(2))


@figure("a11-agsc-frobenius", size=(FULL * 0.8, 2.3), alt=ALT)
def frobenius(c):
    c.rounded_rect(-2.6, -1.3, 2.6, 1.35, 0.2, color="ink", width=0.8)
    c.label((-2.45, 1.2), "G", pos="below right")
    for i, (a, b) in enumerate(zip(A, B)):
        t = [2 * math.pi * k / 144 for k in range(144)]
        pts = [(a * math.cos(s), b * math.sin(s)) for s in t]
        c.path(pts, color="accent", width=1.2 - 0.25 * i, closed=True)
    c.point((0, -0.08), r=2.2)
    c.label((0, -0.08), "e", pos="right", gap=4)
    c.label((0, B[0] - 0.14), r"G_{(1)}", pos="center", size="footnotesize")
    c.label((0, (B[0] + B[1]) / 2), r"G_{(2)}", pos="center", size="footnotesize")
    c.label((0, (B[1] + B[2]) / 2), r"G_{(3)}", pos="center", size="footnotesize")
