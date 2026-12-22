"""A7, Chapter 9, fig:hsam-three. The triangle of inequalities between delta(A), d(A) and dim A.

The program checks the three numbers on hypersurfaces of order s in r variables: the length of A/m^n is a difference
of two binomial coefficients, and its degree in n, found by differences, is r - 1, the dimension.
"""

from math import comb

from mhb.figlib import WIDE, figure, tint


def degree(values):
    d = -1
    while any(values):
        values, d = [b - a for a, b in zip(values, values[1:])], d + 1
    return d


for r in range(1, 5):
    for s in range(1, 4):
        lengths = [comb(n + r - 1, r) - comb(n - s + r - 1, r) for n in range(s, s + 12)]
        assert degree(lengths) == r - 1

ALT = ("Three rounded boxes in a triangle: delta(A), equations, at the top left, d(A), growth, at the top right, and "
       "dim A, chains, at the bottom. Arrows go from delta(A) to d(A), marked Section 5, from d(A) to dim A, marked "
       "Section 5, and from dim A back to delta(A), marked Chapter 7. Each arrow is marked with the sign for at least.")
COL = "accent"
W, HH = 1.5, 0.62
BOX = {"delta": (0, 1.5, r"\delta(A)", "equations"), "d": (3.6, 1.5, "d(A)", "growth"), "dim": (1.8, 0, r"\dim A", "chains")}


@figure("a7-hsam-three", size=(WIDE * 0.65, 2.1), alt=ALT)
def three(c):
    for x, y, tex, words in BOX.values():
        c.rounded_rect(x - W / 2, y - HH / 2, x + W / 2, y + HH / 2, 0.1, color=tint(COL, 0.35), width=0.7)
        c.label((x, y + 0.12), tex, pos="center", size="footnotesize")
        c.text((x, y - 0.15), words, pos="center", size="scriptsize", color="muted")
    up = HH / 2 + 0.05
    c.arrow((W / 2 + 0.05, 1.5), (3.6 - W / 2 - 0.05, 1.5), color=COL, width=0.8)
    c.arrow((3.3, 1.5 - up), (2.2, up), color=COL, width=0.8)
    c.arrow((1.4, up), (0.3, 1.5 - up), color=COL, width=0.8)
    c.label((1.8, 1.5), r"\ge", pos="above", size="footnotesize", gap=4)
    c.text((1.8, 1.5), "Section 5", pos="below", size="scriptsize", gap=4)
    c.label((2.75, 0.75), r"\ge \ \text{Section 5}", pos="right", size="scriptsize", gap=7)
    c.label((0.85, 0.75), r"\text{Chapter 7} \ \ge", pos="left", size="scriptsize", gap=7)
