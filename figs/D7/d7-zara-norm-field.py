"""D7, Chapter 3, fig:zara-norm-field. The nine elements x + y sqrt(2) over F_3 and their norms.

The method: the norm is x^2 - 2 y^2 = x^2 + y^2 modulo 3. The program checks that the norm of a product is the product of
the norms for all 81 pairs, and that the values 1 and 2 occur four times each.
"""

from itertools import product

from mhb.figlib import HALF, figure
from zarakit import cell

F9 = list(product(range(3), repeat=2))
N = {(x, y): (x * x - 2 * y * y) % 3 for x, y in F9}
for a, b in product(F9, repeat=2):
    ab = (a[0] * b[0] + 2 * a[1] * b[1]) % 3, (a[0] * b[1] + a[1] * b[0]) % 3
    assert N[ab] == N[a] * N[b] % 3
assert [list(N.values()).count(v) for v in range(3)] == [1, 4, 4]

ALT = ("A board with 3 by 3 cells for x and y from 0 to 2. The cell (0, 0) has the norm 0, the other four cells with x or "
       "y equal to 0 have the norm 1, and the four cells with x and y not 0 have the norm 2.")


@figure("d7-zara-norm-field", size=(HALF, 2.3), aspect="equal", alt=ALT)
def norm_field(c):
    for (x, y), v in N.items():
        if v:
            c.region(cell(x, y, 1.0), color="series1" if v == 1 else "series2", k=0.72)
        c.label((x, y), str(v), pos="center")
    for i in range(4):
        c.segment((i - 0.5, -0.5), (i - 0.5, 2.5), color="ink", width=0.6)
        c.segment((-0.5, i - 0.5), (2.5, i - 0.5), color="ink", width=0.6)
    for i in range(3):
        c.label((i, -0.75), str(i), pos="center", size="footnotesize", color="muted")
        c.label((-0.75, i), str(i), pos="center", size="footnotesize", color="muted")
    c.label((2.72, -0.75), "x", pos="center", size="footnotesize")
    c.label((-0.75, 2.72), "y", pos="center", size="footnotesize")
