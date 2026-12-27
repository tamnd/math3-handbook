"""F14, Chapter 9, fig:rphf-r-matrix. The braiding of an R-matrix, and the hexagon for the coproduct of R.

The program takes the R-matrix of K[Z/2] with (-1)^(ij) on the degrees i and j. It checks (1 (x) Delta)(R) = R_13 R_12
in the degrees, and that both pictures of the hexagon move a vector in the same way with the same sign.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _braids14 import braid
from _modules14 import flip
from _strings14 import box, down, strand

r = lambda i, j: (-1) ** (i * j)
assert all(r(u, (v + w) % 2) == r(u, w) * r(u, v) for u, v, w in product((0, 1), repeat=3))
half = lambda i, j: (1 + (-1) ** j + (-1) ** i - (-1) ** (i + j)) / 2            # the formula for R in the text
assert all(half(i, j) == r(i, j) for i, j in product((0, 1), repeat=2))


def swap(word, i, sign):
    """R on the factors i and i + 1, then the flip."""
    w = list(word)
    sign *= r(w[i], w[i + 1])
    w[i], w[i + 1] = w[i + 1], w[i]
    return tuple(w), sign


for u, v, w in product((0, 1), repeat=3):
    assert swap(*(lambda x, s: (x, 1, s))(*swap((u, v, w), 0, 1))) == ((v, w, u), r(u, (v + w) % 2))

ALT = ("Two equations between pictures. In the first one a crossing of the strands V and W, where the strand from the "
       "upper left lies in front, is equal to a wide box R on V and W, followed by a crossing without a strand in front. "
       "In the second one a wide box R lies on a strand U and a double strand V tensor W, and then they cross. It is "
       "equal to three strands U, V, W. First a box R lies on U and V, and U crosses V. Then a box R lies on U and W, "
       "and U crosses W. At the bottom the order is V, W, U.")
TOP = 3.6


@figure("f14-rphf-r-matrix", size=(FULL, 2.4), alt=ALT)
def r_matrix(a):
    def name(x, y, tex):
        a.label((x, y), tex, pos="below" if y == 0 else "above", size="small")

    strand(a, [(0.4, TOP), (0.4, 2.6)])
    strand(a, [(1.3, TOP), (1.3, 2.6)])
    low = braid(a, [1], 2, x0=0.4, top=2.6, dx=0.9, dy=1.2, tail=0.2)
    strand(a, [(0.4, low), (0.4, 0.0)])
    strand(a, [(1.3, low), (1.3, 0.0)])
    a.label((2.1, 1.8), "=", pos="center", size="small")
    for x in (2.9, 3.8):
        strand(a, [(x, TOP), (x, 1.9)])
        strand(a, [(x, 0.5), (x, 0.0)])
    flip(a, 2.9, 3.8, 1.9, 0.5)
    box(a, (3.35, 2.6), "R", w=1.4)
    for x in (0.4, 2.9):
        name(x, TOP, "V")
        name(x + 0.9, TOP, "W")
        name(x, 0, "W")
        name(x + 0.9, 0, "V")

    x0, x1, e = 6.0, 7.1, 0.06
    strand(a, [(x0, TOP), (x0, 1.9)])
    strand(a, down([(x0, 1.9), (x1, 0.5)]))
    strand(a, [(x1, 0.5), (x1, 0.0)])
    for s in (-e, e):
        strand(a, [(x1 + s, TOP), (x1 + s, 1.9)])
        strand(a, down([(x1 + s, 1.9), (x0 + s, 0.5)]))
        strand(a, [(x0 + s, 0.5), (x0 + s, 0.0)])
    box(a, ((x0 + x1) / 2, 2.6), "R", w=1.6)
    name(x0, TOP, "U")
    name(x1, TOP, r"V \otimes W")
    name(x0, 0, r"V \otimes W")
    name(x1, 0, "U")
    a.label((8.25, 1.8), "=", pos="center", size="small")

    x = [9.1, 10.0, 10.9]
    strand(a, [(x[0], TOP), (x[0], 2.6)] + down([(x[0], 2.6), (x[1], 1.85)]) + [(x[1], 1.1)]
           + down([(x[1], 1.1), (x[2], 0.3)]) + [(x[2], 0.0)])
    strand(a, [(x[1], TOP), (x[1], 2.6)] + down([(x[1], 2.6), (x[0], 1.85)]) + [(x[0], 0.0)])
    strand(a, [(x[2], TOP), (x[2], 1.1)] + down([(x[2], 1.1), (x[1], 0.3)]) + [(x[1], 0.0)])
    box(a, ((x[0] + x[1]) / 2, 2.95), "R", w=1.4)
    box(a, ((x[1] + x[2]) / 2, 1.45), "R", w=1.4)
    for z, t, b in zip(x, "UVW", "VWU"):
        name(z, TOP, t)
        name(z, 0, b)
