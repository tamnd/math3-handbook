"""A9, Chapter 3, fig:nsol-radical. The radical of gl_2 and the map onto sl_2.

Left: gl_2 as a row of four cells, one cell for the radical CI and three for sl_2. Right: sl_2 as three cells, and a
dot 0. An arrow labeled pi maps gl_2 onto sl_2, and a dashed arrow sends CI to 0. The program checks, with exact
fractions on the basis E_11, E_12, E_21, E_22, that pi(x) = x - (tr x / 2) I has trace 0, kills I, has image of
dimension 3, fixes sl_2, and respects brackets.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint


def unit(i, j):
    return ((Fraction(int((0, 0) == (i, j))), Fraction(int((0, 1) == (i, j)))),
            (Fraction(int((1, 0) == (i, j))), Fraction(int((1, 1) == (i, j)))))


def mul(a, b):
    return tuple(tuple(sum(a[r][k] * b[k][c] for k in range(2)) for c in range(2)) for r in range(2))


def sub(a, b):
    return tuple(tuple(a[r][c] - b[r][c] for c in range(2)) for r in range(2))


def bracket(a, b):
    return sub(mul(a, b), mul(b, a))


I = ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(1)))
ZERO = ((Fraction(0), Fraction(0)), (Fraction(0), Fraction(0)))


def pi(x):
    t = (x[0][0] + x[1][1]) / 2
    return sub(x, tuple(tuple(t * I[r][c] for c in range(2)) for r in range(2)))


GL = [unit(i, j) for i in range(2) for j in range(2)]
assert pi(I) == ZERO
assert all(pi(x)[0][0] + pi(x)[1][1] == 0 for x in GL)
H, E, F = sub(unit(0, 0), unit(1, 1)), unit(0, 1), unit(1, 0)
assert all(pi(x) == x for x in (H, E, F))                       # pi fixes sl_2, so its image has dimension 3
assert all(pi(bracket(a, b)) == bracket(pi(a), pi(b)) for a in GL for b in GL)

ALT = ("Left: a row of four cells labeled gl_2. The first cell, shaded darker, is labeled CI, the radical, of "
       "dimension 1. The other three are labeled sl_2, of dimension 3. Right: a row of three cells labeled sl_2 and, "
       "below it, a dot labeled 0. An arrow labeled pi goes from the left row to the right row, and a dashed arrow "
       "goes from the cell CI to the dot 0.")

S = 0.42


@figure("a9-nsol-radical", size=(FULL, 1.6), alt=ALT)
def radical(c):
    for k in range(4):
        sq = [(k * S, 0), ((k + 1) * S, 0), ((k + 1) * S, S), (k * S, S)]
        c.polygon(sq, fill=tint("accent", 0.55 if k == 0 else 0.85), color="accent", width=0.6)
    c.label((S / 2, S / 2), r"\mathbb{C}I", pos="center", size="footnotesize")
    c.label((2.5 * S, S / 2), r"\mathfrak{sl}_2", pos="center", size="footnotesize")
    c.label((2 * S, S + 0.05), r"\mathfrak{gl}_2", pos="above", size="footnotesize")
    x0 = 3.2
    for k in range(3):
        sq = [(x0 + k * S, 0), (x0 + (k + 1) * S, 0), (x0 + (k + 1) * S, S), (x0 + k * S, S)]
        c.polygon(sq, fill=tint("accent", 0.85), color="accent", width=0.6)
    c.label((x0 + 1.5 * S, S / 2), r"\mathfrak{sl}_2", pos="center", size="footnotesize")
    c.label((x0 + 1.5 * S, S + 0.05), r"\mathfrak{gl}_2 / \mathbb{C}I \cong \mathfrak{sl}_2", pos="above",
            size="footnotesize")
    c.arrow((4 * S + 0.15, S / 2), (x0 - 0.15, S / 2), color="ink", width=0.7, label=r"\pi", pos="above", at=0.5)
    c.point((x0 + 1.5 * S, -0.55), "0", pos="right", color="ink")
    c.arrow((S / 2, -0.04), (x0 + 1.5 * S - 0.08, -0.55), color="muted", width=0.6, dash="dashed")
