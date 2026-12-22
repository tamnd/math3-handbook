"""A10, Chapter 11, fig:tria-ore. The condition F2 of a calculus of fractions, and an example with integers.

The program checks the square of integers, and that it is the one with the smallest t.
"""

from math import gcd

from mhb.figlib import FULL, figure

F, S = 4, 6
T, G = S // gcd(F, S), F // gcd(F, S)
assert (T, G) == (3, 2) and F * T == S * G
assert min(t for t in range(1, 20) if F * t % S == 0) == T

ALT = ("Two squares. In the left one the arrow f goes from X to Y below, and the arrow s from Y' down to Y on the "
       "right. The dashed arrows t from X' down to X and f' from X' to Y' complete it. The arrows s and t are "
       "colored. The right square has Z at its corners and the numbers 4, 6, 3 and 2 in the places of f, s, t and f'.")
W, H, STEP = 2.4, 1.7, 5.2


@figure("a10-tria-ore", size=(0.8 * FULL, 1.75), alt=ALT)
def ore(c):
    names = (("X'", "Y'", "X", "Y"), (r"\mathbb{Z}",) * 4)
    maps = (("f'", "t", "s", "f"), (str(G), str(T), str(S), str(F)))
    for k in range(2):
        x = k * STEP
        for p, t in zip(((x, H), (x + W, H), (x, 0), (x + W, 0)), names[k]):
            c.label(p, t, pos="center")
        g, t, s, f = maps[k]
        c.arrow((x + 0.33, H), (x + W - 0.33, H), dash="dashed", label=g, at=0.5, pos="above")
        c.arrow((x, H - 0.3), (x, 0.3), dash="dashed", color="accent", width=1.1, label=t, at=0.5, pos="left")
        c.arrow((x + W, H - 0.3), (x + W, 0.3), color="accent", width=1.1, label=s, at=0.5, pos="right")
        c.arrow((x + 0.33, 0), (x + W - 0.33, 0), label=f, at=0.5, pos="below")
