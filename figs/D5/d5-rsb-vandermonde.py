"""D5, Chapter 7, fig:rsb-vandermonde. The generator matrix of RS_16[15, 5] by logarithms.

The program builds the powers of alpha with alpha^4 = alpha + 1, evaluates 1, x, ..., x^4 at them and takes logarithms.
"""

from mhb.figlib import FULL, figure

EXP = [1]
for _ in range(14):
    a = EXP[-1] << 1
    EXP.append(a ^ 0b10011 if a & 16 else a)
LOG = {a: e for e, a in enumerate(EXP)}
assert len(LOG) == 15


def mul(a, b):
    return EXP[(LOG[a] + LOG[b]) % 15]


ROWS, row = [], [1] * 15
for j in range(5):
    ROWS.append([LOG[a] for a in row])
    assert ROWS[-1] == [i * j % 15 for i in range(15)]
    row = [mul(a, b) for a, b in zip(row, EXP)]

ALT = ("A table with 5 rows, j = 0 to 4, and 15 columns, i = 0 to 14. The entry in row j and column i is the exponent "
       "i j modulo 15. Row 0 has only zeros, row 1 counts from 0 to 14, row 2 is 0, 2, 4, ..., 14, 1, 3, ..., 13. The "
       "cells with the exponent 0, the element 1, are shaded.")


@figure("d5-rsb-vandermonde", size=(FULL * 0.95, 2.0), alt=ALT)
def draw(c):
    for i in range(15):
        c.label((i + 0.5, 0.45), str(i), pos="center", size="scriptsize", gap=0, color="muted")
    c.label((-0.55, 0.45), r"j \backslash i", pos="center", size="scriptsize", gap=0, color="muted")
    for j, r in enumerate(ROWS):
        c.label((-0.55, -j - 0.5), str(j), pos="center", size="scriptsize", gap=0, color="muted")
        for i, e in enumerate(r):
            p = [(i, -j), (i + 1, -j), (i + 1, -j - 1), (i, -j - 1)]
            if e == 0:
                c.region(p, color="accent")
            c.polygon(p, color="muted", width=0.5)
            c.label((i + 0.5, -j - 0.5), str(e), pos="center", size="footnotesize", gap=0)
