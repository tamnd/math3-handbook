"""A4, Chapter 3, fig:idom-frobenius. The Frobenius map x -> x³ of F_9 = F_3[x]/(x² + 1), as a permutation.

The element a + bα, with α² = -1, is the cell in column a and row b. Since α³ = -α, the cube of a + bα is a - bα: the
map fixes the row b = 0, which is the prime field F_3, and swaps the rows b = 1 and b = 2. The program computes the
cubes in F_9 with pairs of residues and checks this.
"""

from mhb.figlib import HALF, figure, style, tint

P = 3


def mul(x, y):
    a, b = x
    c, d = y
    return ((a * c - b * d) % P, (a * d + b * c) % P)


def cube(x):
    return mul(mul(x, x), x)


F9 = [(a, b) for b in range(P) for a in range(P)]
FR = {x: cube(x) for x in F9}
assert all(FR[(a, b)] == (a, (-b) % P) for a, b in F9)
assert sorted(FR.values()) == sorted(F9)
FIXED = [x for x in F9 if FR[x] == x]
assert FIXED == [(0, 0), (1, 0), (2, 0)]


def name(a, b):
    if b == 0:
        return str(a)
    s = {1: r"\alpha", 2: r"2\alpha"}[b]
    return s if a == 0 else f"{a}+{s}"


ALT = ("A three by three grid of the nine elements a + bα of F_9, with a for the column and b for the row. The "
       "bottom row 0, 1, 2 is shaded: these are fixed by the map. Vertical double arrows join α with 2α, 1 + α with "
       "1 + 2α, and 2 + α with 2 + 2α, the three pairs that the map swaps.")


@figure("a4-idom-frobenius", size=(HALF + 0.4, 2.2), alt=ALT)
def frobenius(c):
    W, H = 1.15, 0.8
    for a, b in F9:
        x, y = a * W, b * H
        fill = tint("accent", 0.7) if b == 0 else tint("ink", 0.95)
        c.path([(x, y), (x + W * 0.86, y), (x + W * 0.86, y + H * 0.55), (x, y + H * 0.55)], closed=True,
               color="muted", width=style.GRID, fill=fill)
        c.label((x + W * 0.43, y + H * 0.275), name(a, b), pos="center", size="scriptsize")
    for a in range(P):
        x = a * W + W * 0.43
        c.arrow((x, 1.55 * H + 0.04), (x, 2 * H - 0.04), color="ink", width=style.VECTOR)
        c.arrow((x, 2 * H - 0.04), (x, 1.55 * H + 0.04), color="ink", width=style.VECTOR)
    c.text(((2 * W + 0.86 * W) / 2, -0.25), "fixed: the prime field", size="scriptsize")
