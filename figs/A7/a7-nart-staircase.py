"""A7, Chapter 3, fig:nart-staircase. The monomials of k[x, y] outside and inside I = (x^2, xy, y^3).

A dot at (a, b) stands for x^a y^b. Filled dots are the monomials outside I, which give a basis of k[x, y]/I; hollow
dots lie in I. The dashed line a + b = 3 marks the monomials of degree 3. The program checks that four monomials lie
outside I, that every monomial of degree 3 lies in I, so (x, y)^3 is inside I, and that y^2 is not in I.
"""

from mhb.figlib import WIDE, figure, tint

GENS = [(2, 0), (1, 1), (0, 3)]
N = 4


def in_ideal(a, b):
    """A monomial lies in a monomial ideal when some generator divides it."""
    return any(a >= g and b >= h for g, h in GENS)


OUT = [(a, b) for a in range(N) for b in range(N) if not in_ideal(a, b)]
assert sorted(OUT) == [(0, 0), (0, 1), (0, 2), (1, 0)]
assert all(in_ideal(a, 3 - a) for a in range(4))   # (x, y)^3 lies in I
assert not in_ideal(0, 2)   # y^2 is outside I, so (x, y)^2 does not lie in I

ALT = ("A four by four grid of dots, x exponents across and y exponents up. The dots 1, x, y and y^2 are filled. All "
       "other dots are hollow, and the generators x^2, xy and y^3 are ringed. A staircase line separates the filled "
       "dots from the rest, and a dashed line runs through the dots of degree 3.")

COL = "accent"
S = 0.5


@figure("a7-nart-staircase", size=(WIDE * 0.6, 2.4), alt=ALT)
def staircase(c):
    c.path([(0, 3.5 * S), (0.5 * S, 3.5 * S), (0.5 * S, 1.5 * S), (1.5 * S, 1.5 * S), (1.5 * S, 0.5 * S),
            (2.5 * S, 0.5 * S), (2.5 * S, -0.3 * S)], color=tint(COL, 0.4), width=0.8)
    c.path([(-0.2 * S, 3.2 * S), (3.2 * S, -0.2 * S)], color="muted", width=0.6, dash="dashed")
    for a in range(N):
        for b in range(N):
            c.point((a * S, b * S), color=COL, hollow=in_ideal(a, b))
    for g, h in GENS:
        c.circle((g * S, h * S), 0.11, color="ink", width=0.6)
    for (a, b), name in {(0, 0): "1", (1, 0): "x", (0, 1): "y", (0, 2): "y^2"}.items():
        c.label((a * S, b * S), name, pos="left" if a == 0 else "below", size="footnotesize")
    c.label((3 * S, -0.1), "a + b = 3", pos="below", size="footnotesize", color="muted")
