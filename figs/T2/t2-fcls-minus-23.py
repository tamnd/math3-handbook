"""T2, Chapter 6, fig:fcls-minus-23. The ideals O, p2 and p2' of Q(sqrt -23), scaled to cells of the same area.

An integer is x + y w with w = (1 + sqrt(-23))/2. The program checks that the ideals have the index 1, 2, 2, that the
shortest vectors of the scaled lattices differ for O and p2, and that conjugation carries p2 to p2'.
"""

import math

from mhb.figlib import FULL, figure

H = math.sqrt(23) / 2
IDEALS = (("\\mathcal{O}_K", 1, lambda x, y: True, (1, 0), (0, 1)),
          ("\\mathfrak{p}_2", 2, lambda x, y: x % 2 == 0, (2, 0), (0, 1)),
          ("\\mathfrak{p}_2'", 2, lambda x, y: (x + y) % 2 == 0, (2, 0), (-1, 1)))


def z(x, y):
    return x + y / 2, y * H


def conj(x, y):
    return x + y, -y


R = range(-12, 13)
for _, n, member, u, v in IDEALS:
    assert member(*u) and member(*v) and abs(u[0] * v[1] - u[1] * v[0]) == n
    # an ideal: multiplication by w sends (x, y) to (-6y, x + y)
    assert all(member(-6 * y, x + y) for x, y in (u, v))
assert all(IDEALS[1][2](x, y) == IDEALS[2][2](*conj(x, y)) for x in R for y in R)
SHORT = [min(math.hypot(*z(x, y)) for x in R for y in R if (x, y) != (0, 0) and m(x, y)) / math.sqrt(n)
         for _, n, m, _, _ in IDEALS]
assert SHORT[0] == 1 and SHORT[1] == SHORT[2] and math.isclose(SHORT[1], math.sqrt(2))

ALT = ("Three panels of dots, each with one shaded cell of the same area. Left, the cell of O is narrow and high, and "
       "the rows are far apart. In the middle, the cell of p2 is wider and lower and leans to the right. On the right, "
       "the cell of p2' leans to the left, and the picture is the mirror image of the middle one.")
XM, YM = 2.0, 2.5


@figure("t2-fcls-minus-23", size=(FULL * 0.9, 2.3), panels=3, alt=ALT)
def plot(*cs):
    for c, (name, n, member, u, v) in zip(cs, IDEALS):
        c.view(-2.4, 2.4, -2.7, 2.7)
        s = 1 / math.sqrt(n)
        a, b = [tuple(s * t for t in z(*w)) for w in (u, v)]
        c.region([(0, 0), a, (a[0] + b[0], a[1] + b[1]), b], color="accent", edge="accent", width=0.8)
        for x in R:
            for y in R:
                p = tuple(s * t for t in z(x, y))
                if member(x, y) and abs(p[0]) <= XM and abs(p[1]) <= YM:
                    c.point(p, color="ink", r=1.6)
        c.label((0, 0), "0", pos="below", size="footnotesize")
        c.caption = f"${name}$"
