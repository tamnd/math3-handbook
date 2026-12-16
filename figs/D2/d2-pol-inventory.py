"""D2, Chapter 10, fig:pol-inventory. The 6 two-colourings of the corners of a square up to symmetry.

The method: the program applies the 8 symmetries of the square, the 4 turns and the 4 reflections i -> r - i mod 4,
to the 16 colourings of the corners 0, 1, 2, 3, sorts them into classes, and checks that the classes by the number
of black corners are 1, 1, 2, 1, 1, the coefficients of the inventory b^4 + b^3 w + 2 b^2 w^2 + b w^3 + w^4.
"""

from itertools import product

from mhb.figlib import WIDE, figure, style

G = [lambda i, r=r: (i + r) % 4 for r in range(4)] + [lambda i, r=r: (r - i) % 4 for r in range(4)]
COLS = list(product((0, 1), repeat=4))
CLASSES = {frozenset(tuple(f[g(i)] for i in range(4)) for g in G) for f in COLS}
assert len(CLASSES) == 6
BYK = [sum(1 for o in CLASSES if sum(next(iter(o))) == k) for k in range(5)]
assert BYK == [1, 1, 2, 1, 1]
DRAWN = [(0, 0, 0, 0), (1, 0, 0, 0), (1, 1, 0, 0), (1, 0, 1, 0), (1, 1, 1, 0), (1, 1, 1, 1)]
assert len({next(o for o in CLASSES if f in o) for f in DRAWN}) == 6
TERMS = ["w^4", "b w^3", "b^2 w^2", "b^2 w^2", "b^3 w", "b^4"]
CORNERS = [(0, 0), (1, 0), (1, 1), (0, 1)]

ALT = ("Six squares in a row with their corners drawn as beads, black or white. They have 0, 1, 2, 2, 3 and 4 black "
       "corners, with the terms w^4, b w^3, b^2 w^2, b^2 w^2, b^3 w and b^4 under them. The two squares with two "
       "black corners are coloured: in the first the black corners are adjacent and in the second they are "
       "opposite.")


@figure("d2-pol-inventory", size=(WIDE, 1.05), alt=ALT)
def inventory(c):
    for k, f in enumerate(DRAWN):
        x0 = 1.8 * k
        col = "series1" if sum(f) == 2 else "ink"
        pts = [(x0 + a, b) for a, b in CORNERS]
        c.polygon(pts, color=col, width=style.VECTOR)
        for p, b in zip(pts, f):
            c.circle(p, 0.14, color=col, width=style.VECTOR, fill=col if b else "white")
        c.label((x0 + 0.5, -0.5), TERMS[k], pos="center", size="footnotesize", color=col)
