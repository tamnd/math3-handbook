"""A6, Chapter 1, fig:lmod-commuting-pair. The lattices of submodules of two Q[x, y]-modules on the plane.

Left: x acts as diag(1, 2) and y as diag(3, 3); the submodules are 0, the two axes and the plane, a diamond. Right: x
acts as N = (0 1; 0 0) and y as 0; the submodules are 0, the line through e1 and the plane, a chain. The program
finds the invariant lines: a line is a submodule when it is spanned by a common eigenvector of the two matrices.
"""

from math import gcd

import numpy as np

from mhb.figlib import FULL, figure


def keeps(m, v):
    """Whether the matrix m maps the line through v into itself: mv and v are dependent."""
    w = m @ v
    return w[0] * v[1] - w[1] * v[0] == 0


def invariant_lines(x, y, size=6):
    """The lines through primitive integer vectors with entries of size at most `size` that both matrices keep.
    When x is not a scalar matrix it keeps at most two lines (each eigenvalue has a line of eigenvectors), so if
    the eigenvectors are integer vectors of small size, the search finds them all."""
    found = []
    for a in range(0, size + 1):
        for b in range(-size, size + 1):
            if (a, b) == (0, 0) or gcd(a, b) != 1 or (a == 0 and b < 0):
                continue
            v = np.array([a, b])
            if keeps(x, v) and keeps(y, v):
                found.append((a, b))
    return found


X1, Y1 = np.diag([1, 2]), np.diag([3, 3])
X2, Y2 = np.array([[0, 1], [0, 0]]), np.zeros((2, 2), dtype=int)
assert (X1 @ Y1 == Y1 @ X1).all() and (X2 @ Y2 == Y2 @ X2).all()
assert X1[0, 0] != X1[1, 1] and X2[0, 1] != 0          # neither x is a scalar matrix
L1, L2 = invariant_lines(X1, Y1), invariant_lines(X2, Y2)
assert sorted(L1) == [(0, 1), (1, 0)]
assert L2 == [(1, 0)]

ALT = ("Two diagrams of dots joined by lines. Left: a diamond with 0 at the bottom, the x-axis and the y-axis in the "
       "middle row, and the plane at the top. Right: a chain of three dots, 0, the line through e1, and the plane.")


def lattice(c, nodes, edges, title):
    for (x, y), lab in nodes.values():
        c.point((x, y), lab, pos="right", r=2.2, color="accent", lcolor="ink")
    for p, q in edges:
        (x0, y0), _ = nodes[p]
        (x1, y1), _ = nodes[q]
        c.segment((x0, y0 + 0.12), (x1, y1 - 0.12), color="ink", width=0.6)
    c.caption = title


@figure("a6-lmod-commuting-pair", size=(FULL, 1.9), panels=2, alt=ALT)
def commuting_pair(a, b):
    nodes = {"0": ((0, 0), "0"), "a": ((-0.8, 0.9), r"\langle e_1 \rangle"),
             "b": ((0.8, 0.9), r"\langle e_2 \rangle"), "V": ((0, 1.8), r"\mathbb{Q}^2")}
    assert len(L1) == 2
    lattice(a, nodes, [("0", "a"), ("0", "b"), ("a", "V"), ("b", "V")],
            r"$x = \operatorname{diag}(1, 2)$, $y = \operatorname{diag}(3, 3)$")
    nodes = {"0": ((0, 0), "0"), "a": ((0, 0.9), r"\langle e_1 \rangle"), "V": ((0, 1.8), r"\mathbb{Q}^2")}
    assert len(L2) == 1
    lattice(b, nodes, [("0", "a"), ("a", "V")], r"$x = N$, $y = 0$")
