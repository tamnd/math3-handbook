"""A7, Chapter 13, fig:grob-orders. The monomials of low degree, numbered in three monomial orders.

Panels 1 and 2: x^a y^b at (a, b) with a + b <= 3, in lex and in grlex. Panels 3 and 4: the monomials of degree 2 in
x, y, z on a triangle, in grlex and grevlex. The program sorts by the definitions, checks that grlex and grevlex agree
for two variables up to degree 6, and that for degree 2 in three variables only y^2 and xz change places.
"""

from functools import cmp_to_key

from mhb.figlib import WIDE, figure, tint


def lex(a, b):
    d = [p - q for p, q in zip(a, b) if p != q]
    return 0 if not d else (1 if d[0] > 0 else -1)


def grlex(a, b):
    return sum(a) - sum(b) or lex(a, b)


def grevlex(a, b):
    d = [p - q for p, q in zip(a, b) if p != q]
    return sum(a) - sum(b) or (0 if not d else (1 if d[-1] < 0 else -1))


def ranked(monomials, order):
    return {m: i + 1 for i, m in enumerate(sorted(monomials, key=cmp_to_key(order)))}


TWO = [(a, b) for a in range(7) for b in range(7 - a)]
assert ranked(TWO, grlex) == ranked(TWO, grevlex)
LOW = [(a, b) for a in range(4) for b in range(4 - a)]
QUAD = [(a, b, 2 - a - b) for a in range(3) for b in range(3 - a)]
G, R = ranked(QUAD, grlex), ranked(QUAD, grevlex)
assert {m for m in QUAD if G[m] != R[m]} == {(0, 2, 0), (1, 0, 1)}
assert G[(1, 0, 1)] == R[(0, 2, 0)] == 4 and G[(0, 2, 0)] == R[(1, 0, 1)] == 3
L1, L2 = ranked(LOW, lex), ranked(LOW, grlex)
assert [m for m in sorted(L1, key=L1.get)] == [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (3, 0)]

NAME = {(2, 0, 0): "x^2", (1, 1, 0): "xy", (1, 0, 1): "xz", (0, 2, 0): "y^2", (0, 1, 1): "yz", (0, 0, 2): "z^2"}
ALT = ("Four panels. First, lex: ten dots at (a, b) with a + b at most 3, numbered up the first column 1 to 4, then 5 to 7, "
       "8 and 9, and 10 at x^3. Second, grlex: the same dots numbered along the diagonals, 1, then 2 and 3, 4 to 6, 7 to 10, "
       "ending at x^3. Third and fourth, a triangle with corners x^2, y^2, z^2 and midpoints xy, xz, yz. In grlex y^2 has "
       "number 3 and xz number 4; in grevlex xz has 3 and y^2 has 4. The other numbers are equal.")
COL = "accent"
S = 0.8


def grid(c, rank, name, place):
    way = sorted(rank, key=rank.get)
    c.path([(a * S, b * S) for a, b in way], color=tint(COL, 0.6), width=0.6)
    for (a, b), i in rank.items():
        c.point((a * S, b * S))
        c.label((a * S, b * S), str(i), pos=place(a, b), size="footnotesize", gap=3)
    c.label((3 * S, 0), "x^3", pos="below", size="footnotesize", color="muted", gap=4)
    c.label((0, 3 * S), "y^3", pos="above", size="footnotesize", color="muted", gap=4)
    c.label((0, 0), "1", pos="below", size="footnotesize", color="muted", gap=4)
    c.text((2.2 * S, 2.7 * S), name, size="footnotesize")


def triangle(c, rank, name):
    at = {m: ((m[1] + m[2] / 2) * 1.35, m[2] * 1.1) for m in rank}
    c.path([at[(2, 0, 0)], at[(0, 2, 0)], at[(0, 0, 2)]], color="muted", width=0.4, closed=True)
    for m, i in rank.items():
        hot = m in ((0, 2, 0), (1, 0, 1))
        # the number stands outside the triangle, the monomial below, inside or to the right
        place = {(2, 0, 0): "left", (1, 1, 0): "above", (0, 2, 0): "right", (1, 0, 1): "left", (0, 1, 1): "right", (0, 0, 2): "left"}[m]
        word = {(1, 0, 1): "right", (0, 1, 1): "left", (0, 0, 2): "right"}.get(m, "below")
        c.point(at[m], color=COL if hot else "ink")
        c.label(at[m], str(i), pos=place, size="footnotesize", color=COL if hot else "ink", gap=5)
        c.label(at[m], NAME[m], pos=word, size="footnotesize", color=COL if hot else "muted", gap=5)
    c.text((2.35, 1.85), name, size="footnotesize")


@figure("a7-grob-orders", size=(WIDE * 0.95, 3.6), panels=4, cols=2, alt=ALT)
def orders(c1, c2, c3, c4):
    grid(c1, L1, "lex", lambda a, b: "left" if a == 0 else "right" if (a, b) == (1, 1) else "above right")
    grid(c2, L2, "grlex = grevlex", lambda a, b: "left" if a == 0 else "below" if (a, b) == (1, 1) else "above right")
    triangle(c3, G, "grlex")
    triangle(c4, R, "grevlex")
