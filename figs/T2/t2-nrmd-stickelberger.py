"""T2, Chapter 2, fig:nrmd-stickelberger. The discriminants of the cubic fields x^3 + ax + b, |a|, |b| <= 5, modulo 4.

For each irreducible polynomial the program starts with the powers of a root and adds integers of (1/p) of the lattice
until none is left. This gives d_K. It checks that there are 42 values, from -1175 to 473, each 0 or 1 modulo 4.
"""

from fractions import Fraction as F
from itertools import product

from mhb.figlib import FULL, figure

LIM = 5


def charpoly(z, a, b):
    """The coefficients of the characteristic polynomial of z in Q[x]/(x^3 + ax + b)."""
    rows, v = [], z
    for _ in range(3):
        rows.append(v)
        v = (-b * v[2], v[0] - a * v[2], v[1])
    (p, q, r), (s, t, u), (x, y, w) = rows
    det = p * (t * w - u * y) - q * (s * w - u * x) + r * (s * y - t * x)
    return p + t + w, p * t - q * s + p * w - r * x + t * w - u * y, det


def discriminant(a, b):
    w, d = [(F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1))], -4 * a ** 3 - 27 * b * b
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        more = True
        while more and d % (p * p) == 0:
            more = False
            for k in range(3):
                for low in product(range(p), repeat=k):
                    z = tuple(sum(ci * wi[j] for ci, wi in zip((*low, 1), w)) / p for j in range(3))
                    if all(t.denominator == 1 for t in charpoly(z, a, b)):
                        w[k], d, more = z, d // (p * p), True
                        break
                if more:
                    break
    return d


DISC = sorted({discriminant(a, b) for a in range(-LIM, LIM + 1) for b in range(-LIM, LIM + 1)
               if all(x ** 3 + a * x + b for x in range(-LIM, LIM + 1))})
assert len(DISC) == 42 and (DISC[0], DISC[-1]) == (-1175, 473)
assert {d % 4 for d in DISC} == {0, 1} and -23 in DISC

ALT = ("Four rows for the residues 3, 2, 1 and 0 modulo 4 over the numbers from -1200 to 500. The rows 0 and 1 carry "
       "points from -1175 to 473, more of them near 0. The rows 2 and 3 carry no point.")


@figure("t2-nrmd-stickelberger", size=(4.8, 1.75), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1420, 580, -1.1, 3.5)
    for r in range(4):
        c.segment((-1220, r), (520, r), color="light", width=0.8)
        c.label((-1235, r), str(r), pos="left", size="footnotesize")
    c.label((-1350, 1.5), r"d_K \bmod 4", pos="left", size="footnotesize")
    c.segment((-1220, -0.55), (520, -0.55), color="ink", width=0.5)
    for x in range(-1000, 501, 500):
        c.tick((x, -0.55), length=3)
        c.label((x, -0.62), str(x), pos="below", size="footnotesize")
    c.segment((0, -0.55), (0, 3.4), color="muted", width=0.4, dash="dashed")
    for d in DISC:
        c.point((d, d % 4), color="accent", r=1.5)
