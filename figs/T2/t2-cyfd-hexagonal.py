"""T2, Chapter 9, fig:cyfd-hexagonal. The ring Z[zeta_3] with the prime elements of norm 3, 4, 7, 13, 19 and 25.

The program lists the elements a + b omega with norm at most 25 or so, finds the prime elements (norm a prime, or the
square of a prime that is 2 modulo 3 for an associate of it), and checks that each norm has 6 or 12 of them, in full
sets of six associates. It checks the distance 1/sqrt(3) from the center of a triangle to its corners.
"""

import math

from mhb.figlib import WIDE, figure, tint

R3 = math.sqrt(3)


def norm(p):
    a, b = p
    return a * a - a * b + b * b


def xy(p):
    a, b = p
    return (a - b / 2, b * R3 / 2)


def rot(p):
    """Multiply by -omega^2 = 1 + omega, the rotation by 60 degrees."""
    a, b = p
    return (a - b, a)


ALL = [(a, b) for a in range(-7, 8) for b in range(-7, 8) if norm((a, b)) <= 28]
PRIMES = [p for p in ALL if norm(p) in (3, 7, 13, 19) or p in [(2, 0), (5, 0)]]
HEX = {}
for p in PRIMES:
    orbit = [p]
    while rot(orbit[-1]) != p:
        orbit.append(rot(orbit[-1]))
    assert len(orbit) == 6 and all(norm(q) == norm(p) for q in orbit)
    HEX[min(orbit)] = orbit
SIZES = {n: sum(len(h) for h in HEX.values() if norm(h[0]) == n) for n in (3, 4, 7, 13, 19, 25)}
assert SIZES == {3: 6, 4: 6, 7: 12, 13: 12, 19: 12, 25: 6}
TRI = [(0, 0), (1, 0), (1, 1)]
CEN = tuple(sum(xy(p)[k] for p in TRI) / 3 for k in (0, 1))
assert all(abs(math.dist(CEN, xy(p)) - 1 / R3) < 1e-12 for p in TRI)

ALT = ("The triangular lattice Z[zeta_3] inside a circle. Large discs with the numbers 3, 4, 7, 13, 19 and 25 are the "
       "prime elements with their norms. Thin hexagons join six associates. Small dots are the other elements. A small "
       "shaded triangle at 0 shows its center, the farthest point from the lattice.")


@figure("t2-cyfd-hexagonal", size=(WIDE, 3.55), alt=ALT)
def plot(c):
    c.region([xy(p) for p in TRI], color="accent", k=0.25, edge="accent", width=0.5)
    for h in HEX.values():
        c.polygon([xy(p) for p in h], color=tint("accent", 0.55), width=0.5)
    seen = {p for h in HEX.values() for p in h}
    for p in ALL:
        if p not in seen:
            c.point(xy(p), color="ink", r=1.3)
    for p in seen:
        c.point(xy(p), color="accent", r=5.4)
        c.label(xy(p), str(norm(p)), pos="center", color="white", size="tiny")
    c.point(CEN, color="ink", r=0.9)
