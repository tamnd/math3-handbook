"""S12, Chapter 7, fig:sqr-machine. Two machines in a row: the first squares a number, the second takes the square
root. (a) 7 goes in, 49 comes out of the first machine and 7 out of the second, so the root undoes the square. (b)
-7 goes in, 49 comes out of the first machine, but 7, not -7, comes out of the second.

Method: the values on the belts are computed: the square as x * x, the root as the number r >= 0 with r * r equal
to the square. The code checks that the last value is the first one in (a) and its opposite in (b).
"""

from mhb.figlib import WIDE, figure
from mhb.figlib.school import kid, machine


def root(a: int) -> int:
    r = 0
    while r * r < a:
        r += 1
    assert r * r == a
    return r


rows = []
for x in (7, -7):
    rows.append([x, x * x, root(x * x)])
assert rows[0][2] == rows[0][0] and rows[1][2] == -rows[1][0]


@figure("s12-sqr-machine", size=(WIDE, 2.6), panels=2, share=True, alt="Two rows of two machines. The first machine squares, the second takes the square root. In the first row 7 goes in, 49 comes out, then 7 comes out. In the second row minus 7 goes in, 49 comes out, then 7 comes out, not minus 7.")
def machines(a, b):
    for c, vals in ((a, rows[0]), (b, rows[1])):
        kid(c, "normalsize")
        machine(c, [r"(\ )^2", r"\sqrt{\ }"], [str(v) for v in vals], w=1.3, gap=1.1, size="normalsize")
    a.caption = "$7$ comes back"
    b.caption = "$-7$ does not come back"
