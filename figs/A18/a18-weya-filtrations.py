"""A18, Chapter 1, fig:weya-filtrations. The grid of monomials x^a d^b of A_1(k) (d for del), twice. Left: the space
F_2 A_1 of the order filtration, the strip b <= 2, open to the right, with its top layer b = 2 darker. Right: the space
B_3 of the Bernstein filtration, the triangle a + b <= 3, with its top layer a + b = 3 darker. Checked: the strip has
3(N + 1) points with a <= N for every N up to 50 (so infinitely many), the triangle has 10 points, which is
C(3 + 2, 2), and dim B_m = C(m + 2, 2) for m <= 8; the top layers have the points with b = 2 and the 4 points with
a + b = 3; and for monomials with exponents up to 3 the product of an element of F_i and one of F_j lies in F_(i+j),
and the same for B_i and B_j, with the top term x^(a+c) d^(b+e)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style, tint  # noqa: E402

from math import comb, factorial  # noqa: E402


def mul(P, Q):
    """The product in A_1 of normal forms {(a, b): coefficient} for x^a d^b."""
    out = {}
    for (a, b), u in P.items():
        for (c, e), v in Q.items():
            for j in range(min(b, c) + 1):
                key = (a + c - j, b + e - j)
                out[key] = out.get(key, 0) + u * v * factorial(j) * comb(b, j) * comb(c, j)
    return {k: v for k, v in out.items() if v}


def order(P):
    return max(b for a, b in P)


def bern(P):
    return max(a + b for a, b in P)


M_ORDER, M_BERN = 2, 3
NA, NB = 5, 4                     # the grid shown: 0 <= a <= NA, 0 <= b <= NB

for N in range(51):
    assert sum(1 for a in range(N + 1) for b in range(N + 3) if b <= M_ORDER) == 3 * (N + 1)
TRI = [(a, b) for a in range(10) for b in range(10) if a + b <= M_BERN]
assert len(TRI) == 10 == comb(M_BERN + 2, 2)
for m in range(9):
    assert sum(1 for a in range(m + 1) for b in range(m + 1) if a + b <= m) == comb(m + 2, 2)
TOP_B = [(a, b) for a, b in TRI if a + b == M_BERN]
assert len(TOP_B) == 4
for a in range(4):
    for b in range(4):
        for c in range(4):
            for e in range(4):
                R = mul({(a, b): 1}, {(c, e): 1})
                assert order(R) == b + e and bern(R) == a + b + c + e
                assert R[(a + c, b + e)] == 1
                assert all(bb < b + e and aa + bb < a + b + c + e for (aa, bb) in R if (aa, bb) != (a + c, b + e))

ALT = ("Two grids of dots, each with an a axis to the right and a b axis upward; the dot at (a, b) stands for x to the "
       "a del to the b. On the left the three bottom rows, b from 0 to 2, are shaded and run off to the right; the row "
       "b = 2 is shaded darker. It is labelled F 2 A 1, b at most 2. On the right the triangle of the 10 dots with "
       "a + b at most 3 is shaded, and its edge of 4 dots with a + b = 3 is shaded darker. It is labelled B 3, a + b "
       "at most 3.")

E = 0.38          # the margin of a shaded region round its dots
GAP = NA + 3.2    # the shift of the right grid


def grid(c, dx, inside, top):
    c.path([(dx - 0.3, -0.7), (dx + NA + 0.6, -0.7)], color="ink", width=style.AXIS, arrow="->")
    c.path([(dx - 0.7, -0.3), (dx - 0.7, NB + 0.6)], color="ink", width=style.AXIS, arrow="->")
    c.label((dx + NA + 0.6, -0.7), "a", pos="right", gap=2)
    c.label((dx - 0.7, NB + 0.6), "b", pos="above", gap=2)
    for x in range(0, NA + 1):
        c.tick((dx + x, -0.7), (0, 1))
    for y in range(0, NB + 1):
        c.tick((dx - 0.7, y), (1, 0))
    for t, y in (("0", 0), ("2", 2), ("4", 4)):
        c.label((dx - 0.7, y), t, pos="left", size="footnotesize", gap=2.6)
    for t, x in (("0", 0), ("3", 3), ("5", 5)):
        c.label((dx + x, -0.7), t, pos="below", size="footnotesize", gap=2.6)
    for a in range(NA + 1):
        for b in range(NB + 1):
            if (a, b) in top:
                c.point((dx + a, b), r=1.9, color="ink")
            elif (a, b) in inside:
                c.point((dx + a, b), r=1.6, color="ink")
            else:
                c.point((dx + a, b), r=1.2, color="muted")


def shade(c, pts, k):
    c.path(pts, color=None, closed=True, fill=tint("accent", k), layer=1)


@figure("a18-weya-filtrations", size=(4.5, 2.1), alt=ALT)
def draw(c):
    strip = {(a, b) for a in range(NA + 1) for b in range(M_ORDER + 1)}
    top_o = {(a, M_ORDER) for a in range(NA + 1)}
    x1 = NA + E
    shade(c, [(-E, -E), (x1, -E), (x1, M_ORDER - 0.5), (-E, M_ORDER - 0.5)], 0.88)
    shade(c, [(-E, M_ORDER - 0.5), (x1, M_ORDER - 0.5), (x1, M_ORDER + E), (-E, M_ORDER + E)], 0.62)
    c.segment((-E, M_ORDER + E), (x1, M_ORDER + E), color="accent", width=style.VECTOR)
    c.label((x1, 1), r"\cdots", pos="right", gap=3)
    grid(c, 0, strip, top_o)
    c.label((NA / 2, -0.7), r"F_2 A_1\colon\ b \leq 2", pos="below", gap=12)

    s, d = M_BERN, GAP
    shade(c, [(d - E, -E), (d + s - 0.5 + E, -E), (d - E, s - 0.5 + E)], 0.88)
    shade(c, [(d + s - 0.5 + E, -E), (d + s + 2 * E, -E), (d - E, s + 2 * E), (d - E, s - 0.5 + E)], 0.62)
    c.segment((d + s + 2 * E, -E), (d - E, s + 2 * E), color="accent", width=style.VECTOR)
    grid(c, d, set(TRI), set(TOP_B))
    c.label((d + NA / 2, -0.7), r"B_3\colon\ a + b \leq 3", pos="below", gap=12)
