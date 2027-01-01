"""A11, Chapter 2, fig:lnag-adjoint. Two elements of SL_2 acting on sl_2 by Ad(g) X = g X g^{-1}.

The basis of sl_2 is e = (0, 1; 0, 0), h = (1, 0; 0, -1), f = (0, 0; 1, 0). The program computes g X g^{-1} and checks:
for t = diag(a, 1/a), Ad(t) e = a^2 e, Ad(t) h = h, Ad(t) f = a^{-2} f; for u = (1, 1; 0, 1), Ad(u) e = e and
Ad(u) h = h - 2e. The left panel draws the plane of e and f with a^2 = 2: the unit square goes to a rectangle of the
same area. The right panel draws the plane of e and h: the unit square goes to a parallelogram.
"""

from fractions import Fraction as Q

from mhb.figlib import FILL, FULL, figure, tint


def mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def inv(g):
    d = g[0][0] * g[1][1] - g[0][1] * g[1][0]
    assert d == 1
    return ((g[1][1], -g[0][1]), (-g[1][0], g[0][0]))


def ad(g, x):
    return mul(mul(g, x), inv(g))


def comb(*terms):
    out = [[Q(0), Q(0)], [Q(0), Q(0)]]
    for c, m in terms:
        for i in range(2):
            for j in range(2):
                out[i][j] += c * m[i][j]
    return tuple(tuple(r) for r in out)


E = ((Q(0), Q(1)), (Q(0), Q(0)))
Hm = ((Q(1), Q(0)), (Q(0), Q(-1)))
F = ((Q(0), Q(0)), (Q(1), Q(0)))
for a in (Q(2), Q(1, 3), Q(-5)):
    t = ((a, Q(0)), (Q(0), 1 / a))
    assert ad(t, E) == comb((a * a, E)) and ad(t, Hm) == Hm and ad(t, F) == comb((1 / (a * a), F))
U = ((Q(1), Q(1)), (Q(0), Q(1)))
assert ad(U, E) == E and ad(U, Hm) == comb((Q(1), Hm), (Q(-2), E))
assert ad(U, F) == comb((Q(-1), E), (Q(1), Hm), (Q(1), F))

A2 = 2.0

ALT = ("Two panels. Left: axes labelled e and f, a grey unit square, and the coloured rectangle of width 2 and height "
       "1/2 that is its image under Ad(t) for t = diag(a, 1/a) with a^2 = 2. Right: axes labelled e and h, a grey "
       "unit square, and the coloured parallelogram with corners 0, e, h - e, h - 2e, its image under Ad(u) for u "
       "the upper unitriangular matrix with entry 1.")


@figure("a11-lnag-adjoint", size=(FULL * 0.9, 1.9), panels=2, alt=ALT)
def adjoint(a, b):
    a.arrow((0, 0), (2.5, 0), width=0.6)
    a.arrow((0, 0), (0, 1.5), width=0.6)
    a.label((2.5, 0), "e", pos="right")
    a.label((0, 1.5), "f", pos="above")
    a.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted")
    a.polygon([(0, 0), (A2, 0), (A2, 1 / A2), (0, 1 / A2)], fill=tint("accent", 0.75), color="accent", layer=FILL)
    a.label((1.6, 1.1), r"\operatorname{Ad}(t)", pos="center", size="footnotesize")
    a.view(-0.4, 2.9, -0.4, 1.7)
    b.arrow((-2.4, 0), (1.5, 0), width=0.6)
    b.arrow((0, 0), (0, 1.5), width=0.6)
    b.label((1.5, 0), "e", pos="right")
    b.label((0, 1.5), "h", pos="above")
    b.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted")
    b.polygon([(0, 0), (1, 0), (-1, 1), (-2, 1)], fill=tint("accent", 0.75), color="accent", layer=FILL)
    b.label((-2, 1), r"h - 2e", pos="above", size="footnotesize")
    b.label((0.9, 1.25), r"\operatorname{Ad}(u)", pos="center", size="footnotesize")
    b.view(-2.6, 1.9, -0.4, 1.7)
