"""A2, Chapter 2, fig:quo-normal-form. The normal form picks one vector in each coset.

Over F_5, W is the line spanned by (1, 2). Its reduced echelon basis is (1, 2) with the pivot in column x, so the
normal form of (x, y) is (x, y) - x (1, 2) = (0, y - 2x): the point of the coset in the column x = 0. The program
computes the normal form of each of the 25 vectors by this rule, checks that two vectors have the same normal form
exactly when their difference is a multiple of (1, 2), and that there are 5 cosets of 5 points each.
"""

from itertools import product

from mhb.figlib import WIDE, figure, style

P = 5
D = (1, 2)
PTS = list(product(range(P), repeat=2))


def nf(v):
    x, y = v
    return (0, (y - 2 * x) % P)


def in_w(v):
    return any(((t * D[0]) % P, (t * D[1]) % P) == v for t in range(P))


for u, v in product(PTS, repeat=2):
    diff = ((u[0] - v[0]) % P, (u[1] - v[1]) % P)
    assert (nf(u) == nf(v)) == in_w(diff)
COSETS = {}
for v in PTS:
    COSETS.setdefault(nf(v), []).append(v)
assert len(COSETS) == 5 and all(len(c) == 5 for c in COSETS.values())
COL = ["ink", "series1", "series2", "series3", "series4"]

ALT = ("A five by five grid of points, coloured in five colours, one for each coset of the line W through (1, 2). "
       "Each colour has one point in the left column x = 0, drawn with a ring: the normal form of the coset. The "
       "points of W, the coset of 0, are black.")


@figure("a2-quo-normal-form", size=(WIDE, 2.4), alt=ALT)
def normal_form(c):
    c.axes(-0.9, 4.7, -0.6, 4.7, xlabel="x", ylabel="y", xticks=(1, 2, 3, 4), yticks=(), zero="")
    c.rounded_rect(-0.3, -0.35, 0.3, 4.35, 0.12, color="muted", width=style.CTRL)
    for rep, pts in sorted(COSETS.items()):
        col = COL[rep[1]]
        for v in pts:
            c.point(v, color=col, r=2.6)
        c.circle(rep, 0.2, color=col, width=style.VECTOR)
    # the 0 of the axes would touch the box, so it is drawn with the y labels, left of the box, with a halo over the x axis
    for y in range(0, 5):
        c.label((-0.36, y), str(y), pos="left", color="ink", size="footnotesize", halo=y == 0)
