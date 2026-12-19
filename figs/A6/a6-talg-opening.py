"""A6, Chapter 8, fig:talg-opening. The words of length 0 to 3 in the letters x and y, the basis of T(R^2).

Row k holds the 2^k words of length k in alphabetical order, with the label T^k and the rank 2^k on the left. The
words x, yx and xyx are in the accent colour, and two arrows go from x and from yx to xyx: the product writes one
word after the other. The program builds the rows and checks the counts and the product.
"""

from itertools import product

from mhb.figlib import FULL, figure

ROWS = [["".join(w) for w in product("xy", repeat=k)] for k in range(4)]
ROWS[0] = ["1"]
assert [len(r) for r in ROWS] == [1, 2, 4, 8]
assert "x" + "yx" == "xyx" and "xy" != "yx"

ALT = ("Four rows of words. Row 0 holds 1, row 1 holds x and y, row 2 holds xx, xy, yx and yy, and row 3 holds the "
       "eight words of length 3 from xxx to yyy. On the left the rows are labelled T 0, T 1, T 2 and T 3 with the "
       "ranks 1, 2, 4 and 8. The words x, yx and xyx are in the accent colour, with arrows from x and from yx to "
       "xyx and the label x times yx equals xyx.")

W, DY = 8.0, 0.75
HOT = {"x", "yx", "xyx"}


def at(k, i):
    return ((i + 0.5) * W / 2 ** k, -DY * k)


@figure("a6-talg-opening", size=(FULL, 2.1), alt=ALT)
def opening(c):
    for k, row in enumerate(ROWS):
        c.label((-0.4, -DY * k), rf"T^{k} \;\; ({2 ** k})", pos="left", size="footnotesize", color="muted")
        for i, w in enumerate(row):
            color = "accent" if w in HOT else "ink"
            c.label(at(k, i), w, pos="center", size="footnotesize", color=color)
    x, yx, xyx = at(1, 0), at(2, 2), at(3, 2)
    c.arrow((x[0] + 0.03, x[1] - 0.18), (xyx[0] - 0.12, xyx[1] + 0.18), color="accent", width=0.6)
    c.arrow((yx[0] - 0.25, yx[1] - 0.15), (xyx[0] + 0.2, xyx[1] + 0.18), color="accent", width=0.6)
    c.label((W + 0.2, -DY * 1.5), r"x \cdot yx = xyx", pos="right", size="footnotesize", color="accent")
