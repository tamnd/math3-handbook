"""A8, Chapter 5, fig:indr-lines. The four lines through 0 in F_3^2 and the action of an upper unitriangular matrix.

The program lists the nine points of F_3^2 with coordinates in {-1, 0, 1}, finds the four lines through 0, builds
GL_2(F_3), and counts the lines that each matrix fixes. It checks the counts 4, 2, 1 and 0 on 2, 12, 16 and 18
matrices, so that the norm of the permutation character is 2. It checks that U = [[1, 1], [0, 1]] fixes the line of
(1, 0) and sends the vertical line to the diagonal, the diagonal to the antidiagonal, and the antidiagonal back to the
vertical line.
"""

import itertools
from collections import Counter

from mhb.figlib import figure

P = 3
VECS = [v for v in itertools.product(range(P), repeat=2) if v != (0, 0)]


def line(v):
    return frozenset(((k * v[0]) % P, (k * v[1]) % P) for k in range(P))


LINES = sorted({line(v) for v in VECS}, key=sorted)
assert len(LINES) == 4


def apply(m, v):
    return ((m[0] * v[0] + m[1] * v[1]) % P, (m[2] * v[0] + m[3] * v[1]) % P)


def image(m, ln):
    return frozenset(apply(m, v) for v in ln)


GL = [m for m in itertools.product(range(P), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % P]
assert len(GL) == 48
FIX = Counter(sum(image(m, ln) == ln for ln in LINES) for m in GL)
assert FIX == {4: 2, 2: 12, 1: 16, 0: 18}
assert sum(n * k * k for k, n in FIX.items()) == 2 * len(GL)

U = (1, 1, 0, 1)
H, V, D, A = line((1, 0)), line((0, 1)), line((1, 1)), line((1, 2))
assert image(U, H) == H and image(U, V) == D and image(U, D) == A and image(U, A) == V
assert sum(image(U, ln) == ln for ln in LINES) == 1

ALT = ("A 3 by 3 grid of points with coordinates -1, 0, 1, and the four lines through the center: horizontal, in "
       "the accent color, vertical, diagonal and antidiagonal. Curved arrows on the right side, marked U, go from "
       "the vertical line to the diagonal, from the diagonal to the antidiagonal, and from the antidiagonal to the "
       "vertical line.")

S = 0.75
DIRS = [((1, 0), r"\langle (1, 0) \rangle", 180, "left"), ((0, 1), r"\langle (0, 1) \rangle", 270, "below"),
        ((1, 1), r"\langle (1, 1) \rangle", 225, "below left"), ((1, -1), r"\langle (1, -1) \rangle", 135, "above left")]


@figure("a8-indr-lines", size=(4.2, 3.2), alt=ALT)
def lines(c):
    R = 1.8 * S
    for k, (d, name, _, pos) in enumerate(DIRS):
        hot = k == 0
        t = R / (d[0] * d[0] + d[1] * d[1]) ** 0.5
        p, q = (-t * d[0], -t * d[1]), (t * d[0], t * d[1])
        c.segment(p, q, color="accent" if hot else "muted", width=1.1 if hot else 0.6)
        c.label(p, name, pos=pos, size="scriptsize", color="accent" if hot else "ink")
    for x in (-1, 0, 1):
        for y in (-1, 0, 1):
            c.point((S * x, S * y), r=1.6)
    r = 1.9 * S
    for a0, a1 in ((50, 85), (-40, 40), (-85, -50)):
        c.arc((0, 0), r, a0, a1, color="ink", width=0.6, arrow="<-")
    c.label((r, 0), "U", pos="right", size="scriptsize")
