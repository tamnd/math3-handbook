"""T6, Chapter 2, fig:clfm-formation. The fields K_m of the class formation (Zhat, Z) for the divisors m of 12.

The field K_m belongs to the open subgroup m Zhat. A line joins K_m to K_{mp} for a prime p and carries the degree p.
Beside K_m stand the order of H^2(K_12/K_m), which is the number of characters of the cyclic group
m Zhat / 12 Zhat, and the invariant of the fundamental class, which is chi_0(F) for the character with
chi_0(F) = m/12 at the Frobenius F = m + 12 Zhat. The program computes both from the group Z/12.
"""

from fractions import Fraction
from math import gcd

from mhb.figlib import FULL, figure

N = 12
DIVS = [m for m in range(1, N + 1) if N % m == 0]


def characters(m):
    # The characters of the subgroup m Z/12 Z of Z/12, given by their values at the generator m, in Q/Z.
    order = N // m
    return [Fraction(b, order) for b in range(order)]


def h2_order(m):
    # H^2(K_12/K_m) is isomorphic to the group of characters (Section 2.1); count them and check the group law.
    chars = characters(m)
    assert all(((x + y) % 1) in chars for x in chars for y in chars)
    return len(chars)


def fundamental_invariant(m):
    # The fundamental class is delta chi_0 with chi_0(m) = m/12; its invariant is chi_0(F) = m/12 modulo Z.
    return Fraction(m, N) % 1


for m in DIVS:
    assert h2_order(m) == N // m
    inv = fundamental_invariant(m)
    assert inv == (Fraction(1, N // m) % 1)

EDGES = [(m, m * p) for m in DIVS for p in (2, 3) if N % (m * p) == 0]
assert all(p in (2, 3) for m, mp in EDGES for p in [mp // m])


def exps(m):
    a = b = 0
    while m % 2 == 0:
        m //= 2
        a += 1
    while m % 3 == 0:
        m //= 3
        b += 1
    return a, b


def pos(m):
    a, b = exps(m)
    return (3.0 * b - 1.6 * a, 1.25 * (a + b))


def side_text(m):
    order = h2_order(m)
    inv = fundamental_invariant(m)
    inv_text = "0" if inv == 0 else r"\tfrac{%d}{%d}" % (inv.numerator, inv.denominator)
    return r"\mathbb{Z}/%d,\ %s" % (order, inv_text)


SIDE = {1: "below", 2: "left", 4: "left", 3: "right", 6: "right", 12: "above"}

ALT = ("A lattice of six fields K_1, K_2, K_3, K_4, K_6, K_12, with K_1 at the bottom and K_12 at the top. Lines join "
       "K_1 to K_2 and K_3, K_2 to K_4 and K_6, K_3 to K_6, and K_4 and K_6 to K_12, each with its degree 2 or 3. "
       "Beside each field stands the group H^2 over K_12 and the invariant of the fundamental class: Z/12 and 1/12 "
       "at K_1, Z/6 and 1/6 at K_2, Z/4 and 1/4 at K_3, Z/3 and 1/3 at K_4, Z/2 and 1/2 at K_6, and Z/1 and 0 "
       "at K_12.")


@figure("t6-clfm-formation", size=(FULL * 0.78, 2.3), alt=ALT)
def plot(c):
    c.view(-6.1, 6.3, -0.95, 4.55)
    r = 0.42
    for m, mp in EDGES:
        (x0, y0), (x1, y1) = pos(m), pos(mp)
        dx, dy = x1 - x0, y1 - y0
        length = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / length, dy / length
        c.segment((x0 + r * ux, y0 + r * uy), (x1 - r * ux, y1 - r * uy), color="muted", width=0.7)
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        nx, ny = -uy, ux
        if nx < 0:
            nx, ny = -nx, -ny
        c.label((mx + 0.28 * nx, my + 0.28 * ny), str(mp // m), pos="center", size="scriptsize", gap=0)
    for m in DIVS:
        x0, y0 = pos(m)
        c.label((x0, y0), "K_{%d}" % m, pos="center", size="small", gap=0)
        side = SIDE[m]
        off = {"left": (-0.45, 0), "right": (0.45, 0), "above": (0, 0.38), "below": (0, -0.38)}[side]
        c.label((x0 + off[0], y0 + off[1]), side_text(m), pos=side, size="footnotesize", color="accent", gap=0)
