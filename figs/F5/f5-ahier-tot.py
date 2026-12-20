"""F5, Chapter 10, fig:ahier-tot. The reduction of thm:ahier-tot for R(x, y, z) iff x z = y.

Row x of the table is the function phi_f(x)(y) = mu z (x z = y) for y = 0, ..., 7, with an arrow up where the search
never ends. The program finds each value by the search and checks the cells without a value: x z is 0 for x = 0 and
even for x = 2, so no z gives y = 1. Only row 1 is total, so A = {1} among x = 0, 1, 2.
"""

from f5kit import table

from mhb.figlib import FULL, figure, tint

XS, YS, BOUND = range(3), range(8), 100


def search(x, y):
    """mu z (x z = y), or None where no z exists: x z is a multiple of x, and 0 when x = 0."""
    if (x == 0 and y != 0) or (x > 0 and y % x != 0):
        assert all(x * z != y for z in range(BOUND))
        return None
    return next(z for z in range(BOUND) if x * z == y)


VALUES = [[search(x, y) for y in YS] for x in XS]
TOTAL = [x for x in XS if None not in VALUES[x]]
assert TOTAL == [1]
assert VALUES[0][1] is None and VALUES[2][1] is None
assert VALUES[0][0] == 0 and VALUES[2][6] == 3

ALT = ("A table with rows x = 0, 1, 2 and columns y = 0 to 7. Row 0: 0, then an up arrow everywhere. Row 1: 0 to 7. "
       "Row 2: 0, up arrow, 1, up arrow, 2, up arrow, 3, up arrow. Row 1, the only total row, is shaded.")


@figure("f5-ahier-tot", size=(FULL * 0.75, 1.3), alt=ALT)
def tot(c):
    c.view(-0.2, 9.6, -2.25, 0.25)
    rows = [[r"x \backslash y"] + [str(y) for y in YS]]
    for x in XS:
        rows.append([str(x)] + [r"\uparrow" if v is None else str(v) for v in VALUES[x]])
    table(c, 0.0, 0.0, [1.4] + [0.95] * len(YS), 0.5, rows,
          shade=lambda i, j: tint("accent", 0.85) if i >= 1 and i - 1 in TOTAL and j >= 1 else None)
