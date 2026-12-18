"""A5, Chapter 7, fig:cycl-periods-17. The sixteen roots of unity of order 17 grouped into periods.

zeta = exp(2 pi i/17), and zeta^a is drawn at angle 2 pi a/17. Left: the cosets of the squares {1, 2, 4, 8, 9,
13, 15, 16}, the periods eta_0 (accent) and eta_1 (ink). Middle: the cosets of the fourth powers {1, 4, 13, 16},
the periods xi_0, xi_2 (two shades of the accent, inside eta_0) and xi_1, xi_3 (ink and grey, inside eta_1).
Right: the cosets of {1, 16}, the pairs zeta^a, zeta^-a, joined by chords and coloured as in the middle. The
program checks that each grouping refines the one before, and the sums of the periods.
"""

import cmath
import math

from mhb.figlib import figure, tint

P = 17
SQ = sorted({a * a % P for a in range(1, P)})
assert SQ == [1, 2, 4, 8, 9, 13, 15, 16]
XI = [[1, 4, 13, 16], [3, 5, 12, 14], [2, 8, 9, 15], [6, 7, 10, 11]]  # xi_0, xi_1, xi_2, xi_3
assert sorted(sum(XI, [])) == list(range(1, 17))
assert all(sorted(a * 3 % P for a in XI[i]) == XI[(i + 1) % 4] for i in range(4))  # sigma_3 cycles them
assert set(XI[0] + XI[2]) == set(SQ)  # xi_0 and xi_2 lie in eta_0
PAIRS = [(a, P - a) for a in range(1, 9)]
for a, b in PAIRS:
    assert any(a in x and b in x for x in XI)  # each pair lies in one xi
Z = [cmath.exp(2j * math.pi * a / P) for a in range(P)]
xi = [sum(Z[a] for a in x) for x in XI]
assert abs(xi[0] + xi[2] - (-1 + math.sqrt(17)) / 2) < 1e-12 and abs(xi[0] * xi[2] + 1) < 1e-12
assert abs(xi[1] * xi[3] + 1) < 1e-12

COL4 = ["accent", "ink", tint("accent", 0.55), tint("ink", 0.55)]


def col8(a):  # the colour of zeta^a by its period of length 4
    return COL4[[i for i in range(4) if a in XI[i]][0]]


def col2(a):
    return "accent" if a in SQ else "ink"


ALT = ("Three copies of the unit circle, each with sixteen dots, the roots of unity of order 17 other than 1. Left: "
       "the eight squares, at exponents 1, 2, 4, 8, 9, 13, 15, 16, are red and the other eight black. Middle: the "
       "red dots split into dark red, exponents 1, 4, 13, 16, and light red, exponents 2, 8, 9, 15, and the black "
       "dots into black, exponents 3, 5, 12, 14, and grey, exponents 6, 7, 10, 11. Right: vertical chords join each "
       "dot to its mirror image across the real axis, in the colours of the middle panel.")


def circle(c):
    c.circle((0, 0), 1.0, color="muted", width=0.5)
    c.point((1, 0), hollow=True, color="muted", r=1.4)
    c.view(-1.25, 1.25, -1.25, 1.25)


def at(a):
    t = 2 * math.pi * a / P
    return (math.cos(t), math.sin(t))


@figure("a5-cycl-periods-17", size=(5.1, 1.9), panels=3, share=True, alt=ALT)
def periods(a, b, c):
    for cv in (a, b, c):
        circle(cv)
    for k in range(1, P):
        a.point(at(k), color=col2(k), r=2.0)
        b.point(at(k), color=col8(k), r=2.0)
    for k, m in PAIRS:
        c.segment(at(k), at(m), color=col8(k), width=0.7)
        c.point(at(k), color=col8(k), r=2.0)
        c.point(at(m), color=col8(m), r=2.0)
    for cv in (a, b, c):
        cv.label(at(1), r"\zeta", pos=math.degrees(2 * math.pi / P), size="scriptsize")
