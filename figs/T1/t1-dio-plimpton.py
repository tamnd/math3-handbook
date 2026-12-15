"""T1, Chapter 9, fig:dio-plimpton. The rows of Plimpton 322 in modern numerals.

The columns are the short side s and the diagonal d of each row, as read by Neugebauer and Sachs and by Robson
(American Mathematical Monthly 109, 2002), with the four miscopied entries corrected (rows 2, 9, 13 and 15; for row
15 the diagonal 53 is read as 106). The program computes the long side l with s^2 + l^2 = d^2 and the number
x = (d + s)/l, and checks that x falls from 2;24 = 2.4 to 1;48 = 1.8 in sexagesimal.
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure

ROWS = [(119, 169), (3367, 4825), (4601, 6649), (12709, 18541), (65, 97), (319, 481), (2291, 3541),
        (799, 1249), (481, 769), (4961, 8161), (45, 75), (1679, 2929), (161, 289), (1771, 3229), (56, 106)]
FIXED = {2, 9, 13, 15}
LONG = [math.isqrt(d * d - s * s) for s, d in ROWS]
assert all(s * s + l * l == d * d for (s, d), l in zip(ROWS, LONG))
X = [F(d + s, l) for (s, d), l in zip(ROWS, LONG)]
assert X[0] == F(12, 5) and X[-1] == F(9, 5) and all(X[i] > X[i + 1] for i in range(14))
assert LONG[:5] == [120, 3456, 4800, 13500, 72]

ALT = ("A table with fifteen rows and four columns: row, short side s, diagonal d, and the long side l computed "
       "from them. The rows are " + "; ".join(f"{i + 1}: {s}, {d}, {l}" for i, ((s, d), l) in
                                               enumerate(zip(ROWS, LONG))) +
       ". The entries corrected for copying errors, in rows 2, 9, 13 and 15, are coloured.")


@figure("t1-dio-plimpton", size=(FULL, 2.9), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.2, 10.2, -0.3, 8.4)
    heads = ["row", "s", "d", "l"]
    for half in range(2):
        x0 = 0.3 + 5.2 * half
        cols = [x0, x0 + 1.4, x0 + 2.8, x0 + 4.2]
        for x, h in zip(cols, heads):
            c.text((x, 8.0), h, size="scriptsize", color="muted")
        c.segment((x0 - 0.3, 7.65), (x0 + 4.7, 7.65), color="muted", width=0.4)
        for r in range(8 * half, min(15, 8 * half + 8)):
            y = 7.2 - 0.95 * (r - 8 * half)
            (s, d), l = ROWS[r], LONG[r]
            fix = r + 1 in FIXED
            c.text((cols[0], y), str(r + 1), size="scriptsize")
            c.text((cols[1], y), str(s), size="scriptsize", color="accent" if fix and r + 1 in (9, 13) else "ink")
            c.text((cols[2], y), str(d), size="scriptsize", color="accent" if fix and r + 1 in (2, 15) else "ink")
            c.text((cols[3], y), str(l), size="scriptsize", color="muted")
