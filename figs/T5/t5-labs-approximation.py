"""T5, Chapter 1, fig:labs-approximation. Three conditions for one rational number: modulo 8, modulo 9, on the real line.

The program checks that x = 2657/5329 is 1 modulo 8 and 2 modulo 9 and less than 1/100 away from 1/2, and it computes
the other fractions m/5329 with m = 65 modulo 72 between 0.47 and 0.53.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

E = 73 ** 2
X = F(2657, E)
assert E == 5329 and X.denominator == E
CLASSES = [(8, X.numerator * pow(E, -1, 8) % 8), (9, X.numerator * pow(E, -1, 9) % 9)]
assert CLASSES == [(8, 1), (9, 2)]
assert abs(X - F(1, 2)) < F(1, 100)
NEAR = [F(m, E) for m in range(65, E, 72) if F(47, 100) <= F(m, E) <= F(53, 100)]
assert [x for x in NEAR if abs(x - F(1, 2)) < F(1, 100)] == [X] and len(NEAR) == 5
assert all(b - a == F(72, E) for a, b in zip(NEAR, NEAR[1:]))

ALT = ("Three rows. The first has eight cells with the numbers 0 to 7, and the cell 1 is filled. The second has nine "
       "cells with the numbers 0 to 8, and the cell 2 is filled. The third is the real line from 0.47 to 0.53, and the "
       "part from 0.49 to 0.51 is thick. The line has five points at equal distances. Only the middle one, 2657/5329, "
       "lies in the thick part, a little left of 0.5. It is filled.")


@figure("t5-labs-approximation", size=(FULL, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.0, 9.4, -4.75, 1.15)
    for row, (n, a) in enumerate(CLASSES):
        y, w = -1.55 * row, 9 / n
        for i in range(n):
            c.polygon([(i * w, y), ((i + 1) * w, y), ((i + 1) * w, y + 0.8), (i * w, y + 0.8)],
                      fill=tint("accent", 0.55) if i == a else None, color="muted", width=0.6)
            c.label(((i + 0.5) * w, y + 0.4), str(i), pos="center", size="footnotesize",
                    color="ink" if i == a else "muted")
        c.label((-0.25, y + 0.4), rf"\mathrm{{mod}}\ {n}", pos="left", size="footnotesize")
    y = -3.5

    def at(x):
        return (float((x - F(47, 100)) / F(6, 100)) * 9, y)

    c.segment((-0.25, y), (9.3, y), color="ink", width=0.8)
    c.segment(at(F(49, 100)), at(F(51, 100)), color="accent", width=2.4)
    for v in (47, 49, 50, 51, 53):
        c.tick(at(F(v, 100)), (0, 1), length=7)
        c.label(at(F(v, 100)), f"0.{v}", pos="below", size="footnotesize", color="muted", gap=6)
    for x in NEAR:
        c.point(at(x), color="ink" if x == X else "accent", hollow=x != X, r=2.8 if x == X else 2.2)
    c.label(at(X), r"\tfrac{2657}{5329}", pos="above", size="footnotesize", gap=5)
    c.label((-0.45, y), r"\mathbb{R}", pos="left", size="footnotesize")
