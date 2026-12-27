"""D14, Chapter 7, fig:shrp-line. Lipton's line of matrices modulo 5, with the permanent of each point.

The program computes the five permanents and checks the formula that finds the first one from the others.
"""

from itertools import permutations
from math import comb, prod

from mhb.figlib import FULL, figure, tint

P = 5
A = [[1, 1, 0], [0, 1, 1], [1, 0, 0]]
R = [[2, 0, 3], [3, 2, 4], [2, 2, 1]]
LINE = [[[(A[i][j] + t * R[i][j]) % P for j in range(3)] for i in range(3)] for t in range(P)]
VALUE = [sum(prod(m[i][s[i]] for i in range(3)) for s in permutations(range(3))) % P for m in LINE]
assert VALUE == [1, 2, 1, 3, 3]
assert sum((-1) ** (t - 1) * comb(4, t) * VALUE[t] for t in range(1, 5)) % P == VALUE[0]

ROWS = "; ".join(f"t = {t}: " + ", ".join(" ".join(map(str, r)) for r in m) for t, m in enumerate(LINE))
ALT = ("Five boxes in a row, joined by a horizontal line that continues to both sides. Each box contains a matrix with three "
       "rows, and above it stands t = 0, 1, 2, 3, 4. The rows are, for " + ROWS + ". Below the boxes stand the permanents 1, 2, 1, 3, 3. The box for t = 0 is "
       "coloured, and the others are white.")


@figure("d14-shrp-line", size=(FULL, 1.45), alt=ALT)
def line(c):
    c.segment((-1.1, 0), (9.9, 0), color="accent", width=1.5)
    for t, m in enumerate(LINE):
        x = 2.2 * t
        c.rounded_rect(x - 0.75, -0.72, x + 0.75, 0.72, 0.1, fill=tint("accent", 0.78) if t == 0 else "white", width=1.0)
        for i in range(3):
            for j in range(3):
                c.label((x + 0.44 * (j - 1), 0.44 * (1 - i)), str(m[i][j]), pos="center", size="footnotesize")
        c.label((x, 1.02), f"t = {t}", pos="center", size="footnotesize")
        c.label((x, -1.05), rf"\mathrm{{perm}} = {VALUE[t]}", pos="center", size="footnotesize")
    c.view(-1.2, 10.0, -1.3, 1.25)
