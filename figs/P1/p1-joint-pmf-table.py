"""P1, Chapter 7, fig:jd-joint-pmf-table. The joint pmf of X and Y for three tosses of a fair coin.

X is the number of heads in the first two tosses, Y the number of heads in all three. The cells hold the joint pmf
in units of 1/8, the right margin the pmf of X and the bottom margin the pmf of Y. The program computes the table
from the 8 outcomes and checks the margins.
"""

from itertools import product

from mhb.figlib import figure, style, tint

P = {}
for w in product((0, 1), repeat=3):
    k = (w[0] + w[1], sum(w))
    P[k] = P.get(k, 0) + 1
assert P == {(0, 0): 1, (0, 1): 1, (1, 1): 2, (1, 2): 2, (2, 2): 1, (2, 3): 1}
ROWS = [sum(P.get((x, y), 0) for y in range(4)) for x in range(3)]
COLS = [sum(P.get((x, y), 0) for x in range(3)) for y in range(4)]
assert ROWS == [2, 4, 2] and COLS == [1, 3, 3, 1]

ALT = ("A table with rows x = 0, 1, 2 and columns y = 0 to 3. The nonzero cells, shaded, are 1, 1 in the first row, "
       "2, 2 in the second and 1, 1 in the third, moving one column to the right in each row. The right margin holds "
       "2, 4, 2 and the bottom margin 1, 3, 3, 1; the corner holds 8.")


def cell(c, x0, y0, fill=None):
    c.polygon([(x0, y0), (x0 + 1, y0), (x0 + 1, y0 + 1), (x0, y0 + 1)], fill=fill, color="ink", width=style.GRID)


@figure("p1-joint-pmf-table", size=(4.2, 2.3), alt=ALT)
def table(c):
    for x in range(3):
        for y in range(4):
            v = P.get((x, y), 0)
            cell(c, y, -x, tint("accent", 0.75 if v == 1 else 0.5) if v else None)
            if v:
                c.label((y + 0.5, -x + 0.5), str(v), pos="center")
        cell(c, 4.25, -x, tint("muted", 0.85))
        c.label((4.75, -x + 0.5), str(ROWS[x]), pos="center")
        c.label((-0.1, -x + 0.5), f"x = {x}", pos="left", size="footnotesize")
    for y in range(4):
        cell(c, y, -3.25, tint("muted", 0.85))
        c.label((y + 0.5, -2.75), str(COLS[y]), pos="center")
        c.label((y + 0.5, 1.05), f"y = {y}", pos="above", size="footnotesize")
    cell(c, 4.25, -3.25, tint("muted", 0.7))
    c.label((4.75, -2.75), "8", pos="center")
    c.text((4.75, 1.05), "X", pos="above", size="footnotesize")
    c.text((-0.1, -2.75), "Y", pos="left", size="footnotesize")
