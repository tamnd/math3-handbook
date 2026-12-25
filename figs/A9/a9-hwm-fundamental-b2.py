"""A9, Chapter 11, fig:hwm-fundamental-b2. The fundamental weights of B_2 in the fundamental chamber.

The program finds omega_1 and omega_2 from <omega_i, alpha_j> = delta_ij and checks that they are eps_1 and
(eps_1 + eps_2)/2, that the points of Q are those with integer coordinates, and that omega_1, omega_2 span the chamber.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

A1, A2 = (1, -1), (0, 1)
W1, W2 = (F(1), F(0)), (F(1, 2), F(1, 2))


def pair(v, a):
    return F(2 * (v[0] * a[0] + v[1] * a[1]), a[0] ** 2 + a[1] ** 2)


assert [pair(W1, A1), pair(W1, A2), pair(W2, A1), pair(W2, A2)] == [1, 0, 0, 1]
ROOTS = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]
assert all(pair(r, s).denominator == 1 for r in ROOTS for s in ROOTS)
POINTS = [(a * W1[0] + b * W2[0], a * W1[1] + b * W2[1]) for a in range(-8, 9) for b in range(-8, 9)]
POINTS = [p for p in POINTS if abs(p[0]) <= 2 and abs(p[1]) <= F(3, 2)]
for p in POINTS:      # in Q exactly when both coordinates are integers
    assert (p[0].denominator == 1) == (p[1].denominator == 1)
S = 1.35
ALT = ("The eight roots of B_2 as arrows from the center: four short ones along the axes and four long ones on the "
       "diagonals. The shaded wedge between the horizontal axis to the right and the diagonal up to the right is the "
       "fundamental chamber. omega_1 is the short root to the right, and omega_2 is half of the diagonal root. Large dots "
       "with integer coordinates are the root lattice, and small dots at the centers of the squares are the other weights.")


def at(p):
    return float(S * p[0]), float(S * p[1])


@figure("a9-hwm-fundamental-b2", size=(FULL, 3.6), alt=ALT)
def chamber(c):
    c.polygon([(0, 0), at((2.2, 0)), at((2.2, 1.55)), at((1.55, 1.55))], fill=tint("accent", 0.85), color=tint("accent", 0.85),
              width=0.3)
    c.segment((0, 0), at((2.2, 0)), color="accent", width=0.6)
    c.segment((0, 0), at((1.55, 1.55)), color="accent", width=0.6)
    for p in POINTS:
        big = p[0].denominator == 1
        c.circle(at(p), 0.065 if big else 0.04, fill="ink" if big else "accent", color="ink" if big else "accent", width=0.5)
    for r in ROOTS:
        c.arrow((0, 0), at((r[0] * 0.95, r[1] * 0.95)), color="muted", width=0.8)
    c.arrow((0, 0), at((0.94, 0)), color="accent", width=1.7)
    c.arrow((0, 0), at((0.46, 0.46)), color="accent", width=1.7)
    c.label(at(W1), r"\omega_1", pos="below", size="small", gap=8, color="accent")
    c.label(at(W2), r"\omega_2", pos="right", size="small", gap=8, color="accent")
    c.label(at(A1), r"\alpha_1", pos="right", size="small", gap=8)
    c.label(at(A2), r"\alpha_2", pos="right", size="small", gap=8)
    c.label(at((1.75, 0.75)), r"\overline{C}", pos="center", size="small", color="accent")
