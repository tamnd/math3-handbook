"""G13, Chapter 7, fig:prj-conic-over-z. The fibres of the conic x^2 + y^2 = z^2 over the primes 2, 3, 5 and 7."""

from itertools import product
from math import cos, pi, sin

from mhb.figlib import FULL, figure

PRIMES = [2, 3, 5, 7]


def points(p):
    """The points of the conic over F_p, with the last nonzero coordinate 1."""
    vectors = [v for v in product(range(p), repeat=3) if any(v) and [x for x in v if x][-1] == 1]
    return [v for v in vectors if (v[0] ** 2 + v[1] ** 2 - v[2] ** 2) % p == 0]


COUNT = [len(points(p)) for p in PRIMES]
assert COUNT == [3, 4, 6, 8]
# over F_2 the form is the square of x + y + z: the coefficients of the square agree modulo 2
SQUARE = {}
for i, j in product(range(3), repeat=2):
    key = tuple(sorted((i, j)))
    SQUARE[key] = (SQUARE.get(key, 0) + 1) % 2
assert {k for k, v in SQUARE.items() if v} == {(0, 0), (1, 1), (2, 2)}
DX, Y0, RX, RY = 3.0, 2.0, 0.85, 1.15

ALT = ("A horizontal line with the primes 2, 3, 5 and 7. Over 2 there are two parallel vertical strokes with 3 dots. Over 3, 5 and 7 "
       "there are ellipses with 4, 6 and 8 dots. The numbers 3, 4, 6 and 8 stand above.")


@figure("g13-prj-conic-over-z", size=(FULL, 2.6), alt=ALT)
def conic(c):
    c.segment((-1.2, 0), (3 * DX + 2.0, 0), color="ink", width=0.9)
    c.label((3 * DX + 2.0, 0), "\\operatorname{Spec} \\mathbb{Z}", pos="right", gap=5)
    c.label((3 * DX + 2.0, Y0), "C", pos="right", gap=5)
    for i, (p, n) in enumerate(zip(PRIMES, COUNT)):
        x = i * DX
        c.point((x, 0), color="ink", r=2.2)
        c.label((x, 0), str(p), pos="below", gap=6)
        c.label((x, Y0 + RY), str(n), pos="above", gap=9, color="accent")
        if p == 2:
            for s in (-0.09, 0.09):
                c.segment((x + s, Y0 - RY), (x + s, Y0 + RY), color="muted", width=1.1)
            for j in (-1, 0, 1):
                c.point((x, Y0 + 0.7 * j), color="accent", r=2.6)
            continue
        c.curve([(x + RX * cos(t * pi / 60), Y0 + RY * sin(t * pi / 60)) for t in range(121)], color="muted", width=1.1)
        for j in range(n):
            a = 2 * pi * (j + 0.5) / n
            c.point((x + RX * cos(a), Y0 + RY * sin(a)), color="accent", r=2.4)
