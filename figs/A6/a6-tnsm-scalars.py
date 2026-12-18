"""A6, Chapter 5, fig:tnsm-scalars. The ring Z[i] ⊗ Z/p = Z[i]/(p) as the points a + bi with a, b mod p.

The program multiplies a + bi by the rule i^2 = -1 modulo p, for p = 2, 3, 5. It checks that 1 + i is nilpotent
mod 2 and the units are 1 and i; that every nonzero element is a unit mod 3, so Z[i]/(3) is a field with 9
elements; and that mod 5 the nonzero elements that are not units lie on the two lines a + 2b = 0 and a - 2b = 0,
4 on each, that the 16 units are the rest, and that e = 3 + 4i and 1 - e = 3 + i are idempotents with e(1 - e) = 0.
"""

from mhb.figlib import FULL, figure


def mul(u, v, p):
    return ((u[0] * v[0] - u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)


def elements(p):
    return [(a, b) for a in range(p) for b in range(p)]


def units(p):
    return {u for u in elements(p) if any(mul(u, v, p) == (1, 0) for v in elements(p))}


assert mul((1, 1), (1, 1), 2) == (0, 0) and units(2) == {(1, 0), (0, 1)}
assert units(3) == set(elements(3)) - {(0, 0)}
LINE1 = {(a, b) for a, b in elements(5) if (a + 2 * b) % 5 == 0} - {(0, 0)}
LINE2 = {(a, b) for a, b in elements(5) if (a - 2 * b) % 5 == 0} - {(0, 0)}
assert len(LINE1) == len(LINE2) == 4 and not LINE1 & LINE2
assert set(elements(5)) - units(5) - {(0, 0)} == LINE1 | LINE2 and len(units(5)) == 16
E, F = (3, 4), (3, 1)
assert mul(E, E, 5) == E and mul(F, F, 5) == F and mul(E, F, 5) == (0, 0) and ((E[0] + F[0]) % 5, (E[1] + F[1]) % 5) == (1, 0)
assert E in LINE2 and F in LINE1

ALT = ("Three panels of dots, the elements a + bi of Z[i]/(p) with a across and b up, for p = 2, 3 and 5. The dot 0 "
       "is hollow and the units are black. For p = 2 the dot 1 + i is coloured: it is nilpotent. For p = 3 all eight "
       "nonzero dots are units. For p = 5 the nonzero non-units lie on two lines through 0, four dots on each, in two "
       "colours; the idempotents e = 3 + 4i and 1 - e = 3 + i are labelled, one on each line.")


def grid(c, p, special):
    for z in elements(p):
        if z == (0, 0):
            c.point(z, hollow=True, r=2.0)
        else:
            c.point(z, color=special.get(z, "ink"), r=2.0)
    c.label(((p - 1) / 2, -0.9), f"p = {p}", pos="center", size="scriptsize", gap=0)
    c.view(-0.6, p + 0.2, -1.2, 4.4)


@figure("a6-tnsm-scalars", size=(FULL, 2.3), panels=3, ratios=(2.8, 3.8, 5.8), alt=ALT)
def scalars(c2, c3, c5):
    grid(c2, 2, {(1, 1): "series1"})
    c2.label((1, 1), "1 + i", pos="above", size="scriptsize", color="series1")
    c2.label((0, 1), "i", pos="above", size="scriptsize")
    c2.label((1, 0), "1", pos="right", size="scriptsize")
    grid(c3, 3, {})
    c3.label((0, 1), "i", pos="left", size="scriptsize")
    c3.label((1, 0), "1", pos="below", size="scriptsize")
    grid(c5, 5, {**{z: "series1" for z in LINE1}, **{z: "series2" for z in LINE2}})
    c5.label(E, "e", pos="right", size="scriptsize", color="series2")
    c5.label(F, "1 - e", pos="right", size="scriptsize", color="series1")
    c5.label((1, 0), "1", pos="below", size="scriptsize")
