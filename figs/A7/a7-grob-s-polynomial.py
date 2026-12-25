"""A7, Chapter 13, fig:grob-s-polynomial. The S-polynomial of f = x^3 - y^2 and g = x y^2 - x in grlex.

The program computes the least common multiple L of the leading monomials, the two shifts and S(f, g), and checks
that L cancels and that x^3 - y^4 remains.
"""

from mhb.figlib import WIDE, figure, tint

F, G = {(3, 0): 1, (0, 2): -1}, {(1, 2): 1, (1, 0): -1}


def lead(p):
    return max(p, key=lambda m: (sum(m), m))


LF, LG = lead(F), lead(G)
assert (LF, LG) == ((3, 0), (1, 2))
L = tuple(max(a, b) for a, b in zip(LF, LG))
U, V = tuple(a - b for a, b in zip(L, LF)), tuple(a - b for a, b in zip(L, LG))
assert (L, U, V) == ((3, 2), (0, 2), (2, 0))
SP = {}
for p, t, s in ((F, U, 1), (G, V, -1)):
    for (a, b), c in p.items():
        k = (a + t[0], b + t[1])
        SP[k] = SP.get(k, 0) + s * c
SP = {k: c for k, c in SP.items() if c}
assert SP == {(3, 0): 1, (0, 4): -1}

ALT = ("Dots on a grid with the exponent of x across and the exponent of y up. Arrows move the terms x^3 and y^2 of f up by "
       "two, to x^3y^2 and y^4. Arrows move the terms xy^2 and x of g right by two, to x^3y^2 and x^3. The dot x^3y^2 is marked "
       "L. The points y^4 and x^3 have a ring, and x^3 also has a filled dot, since it is a term of f.")
COL, OTHER = "accent", "ink"
S = 0.62


@figure("a7-grob-s-polynomial", size=(WIDE * 0.7, 2.7), alt=ALT)
def spolynomial(c):
    c.grid(0, 3 * S, 0, 4 * S, step=S)

    def at(m):
        return (m[0] * S, m[1] * S)

    for p, t, col in ((F, U, COL), (G, V, OTHER)):
        for m in p:
            end = (m[0] + t[0], m[1] + t[1])
            d = [0.1 if t[0] else 0, 0.1 if t[1] else 0]
            c.arrow((at(m)[0] + d[0], at(m)[1] + d[1]), (at(end)[0] - d[0], at(end)[1] - d[1]), color=tint(col, 0.35), width=0.9)
            c.point(at(m), color=col)
    c.point(at(L), color=COL, r=2.4)
    for m in SP:
        c.circle(at(m), 0.07, color="ink", width=0.9)
    c.label(at((3, 0)), "x^3", pos="right", gap=7)
    c.label(at((0, 2)), "y^2", pos="left", color=COL, gap=5)
    c.label(at((1, 2)), "xy^2", pos="above", gap=5)
    c.label(at((1, 0)), "x", pos="below", gap=5)
    c.label(at(L), "L = x^3y^2", pos="right", color=COL, gap=6)
    c.label(at((0, 4)), "y^4", pos="left", gap=7)
    c.label((3 * S, S), r"\cdot\, y^2", pos="right", size="footnotesize", color=COL, gap=3)
    c.label((2 * S, 2 * S), r"\cdot\, x^2", pos="above", size="footnotesize", gap=3)
