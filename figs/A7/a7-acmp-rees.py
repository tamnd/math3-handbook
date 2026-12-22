"""A7, Chapter 8, fig:acmp-rees. The Rees algebra of I = (2) in Z, one row for each graded piece I^n t^n.

Row n marks the integers between -8 and 8 that lie in I^n = (2^n). The program checks that the product with 2t takes
I^n t^n into I^(n+1) t^(n+1), and follows 1, 2t, 4t^2, 8t^3.
"""

from mhb.figlib import WIDE, figure, tint

ROWS = 4
MARKS = [[a for a in range(-8, 9) if a % 2 ** n == 0] for n in range(ROWS)]
assert [len(r) for r in MARKS] == [17, 9, 5, 3]
assert all(2 * a % 2 ** (n + 1) == 0 for n in range(ROWS) for a in MARKS[n])
CHAIN = [(2 ** n, n) for n in range(ROWS)]
assert all(b[0] == 2 * a[0] for a, b in zip(CHAIN, CHAIN[1:]))

ALT = ("Four rows of dots over the integers from -8 to 8, labeled A, I t, I^2 t^2 and I^3 t^3 from the bottom. The rows "
       "mark all integers, the even ones, the multiples of 4, and -8, 0 and 8. Arrows marked 2t go up from 1 to 2, from 2 "
       "to 4 and from 4 to 8.")
COL = "accent"
DY = 1.9


@figure("a7-acmp-rees", size=(WIDE * 0.95, 2.1), alt=ALT)
def rees(c):
    for n in range(ROWS):
        y = n * DY
        c.segment((-8.5, y), (8.5, y), color=tint(COL, 0.7), width=0.5)
        c.label((-8.9, y), ["A", "I\\,t", "I^2t^2", "I^3t^3"][n], pos="left", size="footnotesize")
        for a in MARKS[n]:
            c.point((a, y), color=COL, r=1.9)
    for (a, n), (b, m) in zip(CHAIN, CHAIN[1:]):
        dx, dy = b - a, DY
        s = 0.3 / (dx * dx + dy * dy) ** 0.5
        c.arrow((a + s * dx, n * DY + s * dy), (b - s * dx, m * DY - s * dy), color="ink", width=0.8)
        c.label(((a + b) / 2, (n + 0.5) * DY), "2t", pos="right" if dx < 3 else "below right", size="scriptsize")
    for a in range(-8, 9, 2):
        c.label((a, -0.2), str(a), pos="below", size="scriptsize", color="muted")
