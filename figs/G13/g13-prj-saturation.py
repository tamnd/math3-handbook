"""G13, Chapter 7, fig:prj-saturation. The ideals (x) and (x^2, xy) in the plane and in P^1."""

from mhb.figlib import FULL, figure

GAP, R = 5.2, 1.7


def normal_forms(ideal, n):
    """The monomials x^i y^j of degree n that are not in a monomial ideal, given by exponents."""
    return [(i, n - i) for i in range(n + 1) if not any(i >= a and n - i >= b for a, b in ideal)]


I, J = [(1, 0)], [(2, 0), (1, 1)]
# the two quotient rings differ only in degree 1, by the class of x
assert normal_forms(J, 1) == [(0, 1), (1, 0)] and normal_forms(I, 1) == [(0, 1)]
assert all(normal_forms(I, n) == normal_forms(J, n) for n in [0, *range(2, 9)])

ALT = ("Left, coordinate axes with the line x = 0 drawn thick. Middle, the same line with a point and a short thick horizontal stroke "
       "at the origin. Right, a horizontal line, the projective line, with one point (0 : 1).")


@figure("g13-prj-saturation", size=(FULL, 2.2), alt=ALT)
def saturation(c):
    for x0, name in ((0, "(x)"), (GAP, "(x^2, xy)")):
        c.arrow((x0 - R, 0), (x0 + R, 0), color="muted", width=0.7)
        c.label((x0 + R, 0), "x", pos="right", gap=3)
        c.segment((x0, -R), (x0, R), color="accent", width=1.8)
        c.label((x0, -R), name, pos="below", gap=8)
    c.segment((GAP - 0.42, 0), (GAP + 0.42, 0), color="accent", width=4.0)
    c.point((GAP, 0), color="ink", r=2.6)
    x0 = 2 * GAP
    c.segment((x0 - R, 0), (x0 + R, 0), color="ink", width=1.0)
    c.point((x0, 0), color="accent", r=3.0)
    c.label((x0, 0), "(0 : 1)", pos="above", gap=6)
    c.label((x0, -R), "\\mathbb{P}^1", pos="below", gap=8)
