"""D2, Chapter 3, fig:pst-worpitzky. The words f: [n] -> [x] sorted by their permutation, for n = 2 and n = 3.

Each word f is a point (f(1), ..., f(n)) of the grid [x]^n. Its permutation w lists the places 1, ..., n in the
order of the values f, with ties in increasing order of places. Left, n = 2 and x = 4: the 10 points with
f(1) <= f(2) belong to w = 12 and the 6 points with f(1) > f(2) to w = 21, and 16 = C(5, 2) + C(4, 2). Right, n = 3
and x = 3: the 27 points of the cube drawn in a parallel projection, coloured by the number d of descents of w. The
permutation with d = 0 has 10 = C(5, 3) points, the four with d = 1 have C(4, 3) = 4 points each, and the one with
d = 2 has 1 point. The method: the program computes the permutation of every point, counts the points of each
class, and checks the counts against C(x - d + n - 1, n) and the sums 16 and 27.
"""

from itertools import product
from math import comb

from mhb.figlib import FULL, figure, style


def perm(f):
    return tuple(sorted(range(1, len(f) + 1), key=lambda i: (f[i - 1], i)))


def des(w):
    return sum(w[i] > w[i + 1] for i in range(len(w) - 1))


X2, X3 = 4, 3
P2 = list(product(range(1, X2 + 1), repeat=2))
P3 = list(product(range(1, X3 + 1), repeat=3))
for n, x, pts in ((2, X2, P2), (3, X3, P3)):
    by = {}
    for f in pts:
        w = perm(f)
        assert all(f[w[i] - 1] < f[w[i + 1] - 1] for i in range(n - 1) if w[i] > w[i + 1])
        by[w] = by.get(w, 0) + 1
    assert all(k == comb(x - des(w) + n - 1, n) for w, k in by.items())
    assert sum(by.values()) == x ** n
assert sum(des(perm(f)) == 1 for f in P3) == 16

ALT = ("Left: a 4 by 4 grid of points with the diagonal drawn; the points on and above the diagonal are filled dots, "
       "the points below it are hollow dots of a second colour. Right: a 3 by 3 by 3 cube of points drawn in a "
       "slanted view; ten points are filled dots of the first colour, sixteen are hollow dots of a second colour and "
       "one point, (3, 2, 1) on an edge of the cube, is a larger dot of a third colour.")

STYLE = {0: ("series1", False, 2.0), 1: ("series2", True, 2.0), 2: ("series3", False, 3.0)}


@figure("d2-pst-worpitzky", size=(FULL, 2.2), alt=ALT)
def worpitzky(c):
    c.segment((0.6, 0.6), (4.4, 4.4), color="muted", width=style.CTRL, dash="dashed")
    for f in P2:
        col, hollow, r = STYLE[des(perm(f))]
        c.point(f, color=col, hollow=hollow, r=r)
    for v in range(1, X2 + 1):
        c.label((v, 0.6), str(v), pos="below", size="scriptsize", color="muted")
        c.label((0.6, v), str(v), pos="left", size="scriptsize", color="muted")
    c.label((2.5, 0.2), "f(1)", pos="below", size="footnotesize")
    c.label((0.2, 2.5), "f(2)", pos="left", size="footnotesize")

    def proj(p):
        a, b, h = p
        return (7.4 + 1.25 * a + 0.55 * b, 0.2 + 0.45 * b + 1.15 * h - 0.6)

    for a, b, h in product((1, X3), repeat=3):
        for d in range(3):
            q = [a, b, h]
            if q[d] == 1:
                q[d] = X3
                c.segment(proj((a, b, h)), proj(tuple(q)), color="light", width=style.GRID)
    for f in sorted(P3, key=lambda f: -f[1]):
        col, hollow, r = STYLE[des(perm(f))]
        c.point(proj(f), color=col, hollow=hollow, r=r)
    c.label(proj((2, 0.5, 1)), "f(1)", pos="below", size="footnotesize")
    c.label(proj((3.6, 2, 0.6)), "f(2)", pos="right", size="footnotesize")
    c.label(proj((0.5, 1, 2)), "f(3)", pos="left", size="footnotesize")
