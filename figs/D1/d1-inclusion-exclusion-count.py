"""D1, Chapter 5, fig:ie-count. How the formula counts one element that lies in exactly three of the sets.

The element x lies in A_1, A_2, A_3 and in no other A_i. The terms of the sum over J that see x are the J inside
{1, 2, 3}: one with |J| = 0, three with |J| = 1, three with |J| = 2 and one with |J| = 3. With the signs (-1)^|J| they
give 1 - 3 + 3 - 1 = 0, so x adds nothing to the count of the elements in none of the sets. The method: the program
lists the subsets of {1, 2, 3} by size, checks the column sizes against C(3, j), and checks that the signed total is 0.
"""

from itertools import combinations
from math import comb

from mhb.figlib import WIDE, figure, style, tint

COLS = [list(combinations((1, 2, 3), j)) for j in range(4)]
assert [len(col) for col in COLS] == [comb(3, j) for j in range(4)] == [1, 3, 3, 1]
assert sum((-1) ** j * len(col) for j, col in enumerate(COLS)) == 0


def name(J):
    return r"\varnothing" if not J else r"\{" + ",".join(map(str, J)) + r"\}"


DX, DY = 1.05, 0.36

ALT = ("Four columns headed |J| = 0, 1, 2, 3. They list the empty set; then {1}, {2}, {3}; then {1,2}, {1,3}, {2,3}; "
       "then {1,2,3}. Under the columns the signed counts read +1, -3, +3, -1, and the total at the right is 0.")


@figure("d1-inclusion-exclusion-count", size=(WIDE, 1.85), alt=ALT)
def count(c):
    for j, col in enumerate(COLS):
        x = j * DX
        c.label((x, 0.42), f"|J| = {j}", pos="center", size="footnotesize")
        k = 0.8 if j % 2 == 0 else 0.55
        c.rounded_rect(x - 0.42, -3 * DY + 0.1, x + 0.42, 0.2, 0.05, color=None,
                       fill=tint("accent" if j % 2 == 0 else "muted", k))
        for i, J in enumerate(col):
            c.label((x, -i * DY), name(J), pos="center", size="footnotesize")
        sign = "+" if j % 2 == 0 else "-"
        c.label((x, -3 * DY - 0.15), f"{sign}{len(col)}", pos="center")
    c.segment((-0.45, -3 * DY + 0.02), (3 * DX + 0.45, -3 * DY + 0.02), color="muted", width=style.CTRL)
    c.label((3 * DX + 0.75, -3 * DY - 0.15), "= 0", pos="right")
