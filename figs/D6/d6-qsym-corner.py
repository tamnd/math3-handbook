"""D6, Chapter 5, fig:qsym-corner. The fillings of the shape (2, 1) split into two cones.

A filling a, b / c with entries at least 0 has a <= b and a <= c. The program maps it to the lattice point
(b - a, c - a) and to the value a. It counts the fillings of each size n = 0, ..., 6 in the two parts b <= c and
c < b, and checks the counts 1, 1, 2, 3, 4, 5, 7 and 0, 1, 1, 2, 3, 4, 5, whose sum is 1, 2, 3, 5, 7, 9, 12.
"""

from mhb.figlib import FULL, figure


def count(n, keep):
    return sum(1 for a in range(n + 1) for b in range(a, n + 1) for c in range(a, n + 1)
               if a + b + c == n and keep(b, c))


WEAK = [count(n, lambda b, c: b <= c) for n in range(7)]
STRICT = [count(n, lambda b, c: c < b) for n in range(7)]
assert WEAK == [1, 1, 2, 3, 4, 5, 7]
assert STRICT == [0, 1, 1, 2, 3, 4, 5]
assert [u + v for u, v in zip(WEAK, STRICT)] == [1, 2, 3, 5, 7, 9, 12]

B = 0.38     # the cells of the shape
S = 0.3      # the step of the lattice
K = 4        # the largest difference drawn
X0 = 1.6     # the left end of the lattice

ALT = ("Left: the shape with two cells in row 1, labeled a and b, and one cell in row 2, labeled c. Right: the "
       "lattice points (b - a, c - a) for differences 0 to 4, with the horizontal axis labeled b - a and the "
       "vertical axis labeled c - a. A dashed diagonal line marks b = c. The points on and above the diagonal, "
       "where b <= c, are filled dots; the points below it, where c < b, are hollow dots.")


@figure("d6-qsym-corner", size=(FULL, 1.9), alt=ALT)
def corner(c):
    for (i, j), name in (((0, 0), "a"), ((0, 1), "b"), ((1, 0), "c")):
        x, y = j * B, 0.9 - i * B
        c.polygon([(x, y), (x + B, y), (x + B, y - B), (x, y - B)], width=0.6)
        c.label((x + B / 2, y - B / 2), name, pos="center", size="small")
    c.arrow((X0 - 0.15, 0), (X0 + (K + 0.7) * S, 0), width=0.5, color="muted")
    c.arrow((X0, -0.15), (X0, (K + 0.7) * S), width=0.5, color="muted")
    c.label((X0 + (K + 0.7) * S, 0), r"b - a", pos="right", size="small")
    c.label((X0, (K + 0.7) * S), r"c - a", pos="above", size="small")
    c.segment((X0, 0), (X0 + (K + 0.4) * S, (K + 0.4) * S), color="muted", width=0.6, dash="dashed")
    c.label((X0 + (K + 0.4) * S, (K + 0.4) * S), r"b = c", pos="above right", size="small")
    for u in range(K + 1):
        for v in range(K + 1):
            c.point((X0 + u * S, v * S), hollow=v < u, r=2.0)
