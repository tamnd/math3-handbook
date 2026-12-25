"""T8, Chapter 7, fig:dsie-unknowns. The matrix of the linear system for the cube root of 2 with m = 2 and k = 3.

The program builds the system from the conditions: the coordinates of the divided derivatives of P0 - alpha P1 at
alpha, with alpha^3 = 2, in the basis 1, alpha, alpha^2. It checks the rows of the text and the dimension 2 of the
solutions by checking the two solutions of the text.
"""

from math import comb

from mhb.figlib import figure

K, M = 3, 2


def coords(s):
    """alpha^s = 2^(s // 3) alpha^(s % 3)."""
    v = [0, 0, 0]
    v[s % 3] = 2 ** (s // 3)
    return v


ROWS = []
for j in range(M):
    for e in range(3):
        ROWS.append([comb(i, j) * coords(i - j)[e] if i >= j else 0 for i in range(K + 1)]
                    + [-comb(i, j) * coords(i - j + 1)[e] if i >= j else 0 for i in range(K + 1)])
assert ROWS[0] == [1, 0, 0, 2, 0, 0, -2, 0] and ROWS[3] == [0, 1, 0, 0, 0, 0, 0, -6]
for sol in ([2, 0, 0, 2, 0, 0, 3, 0], [0, 6, 0, 0, 4, 0, 0, 1]):
    assert all(sum(a * b for a, b in zip(r, sol)) == 0 for r in ROWS)
HEAD = ["g_0", "g_1", "g_2", "g_3", "h_0", "h_1", "h_2", "h_3"]
SIDE = ["1", r"\alpha", r"\alpha^2"] * 2

ALT = ("A table with 6 rows and 8 columns. The columns are g_0 to g_3 and h_0 to h_3, the rows are the coordinates "
       "at 1, alpha and alpha squared for j = 0 and for j = 1. The nonzero entries are small integers from -6 to 3. "
       "Empty cells are zeros.")


@figure("t8-dsie-unknowns", size=(4.4, 2.6), aspect="equal", alt=ALT)
def plot(c):
    c.view(-2.4, 8.2, -6.4, 1.2)
    for r in range(7):
        c.path([(0, -r), (8, -r)], color="ink" if r in (0, 3, 6) else "light", width=0.6 if r in (0, 3, 6) else 0.4)
    for k in range(9):
        c.path([(k, 0), (k, -6)], color="ink" if k in (0, 4, 8) else "light", width=0.6 if k in (0, 4, 8) else 0.4)
    for k, h in enumerate(HEAD):
        c.label((k + 0.5, 0), h, pos="above", size="footnotesize")
    for r, s in enumerate(SIDE):
        c.label((0, -r - 0.5), s, pos="left", size="footnotesize")
    c.label((-1.3, -1.5), "j = 0", pos="left", size="footnotesize", color="muted")
    c.label((-1.3, -4.5), "j = 1", pos="left", size="footnotesize", color="muted")
    for r, row in enumerate(ROWS):
        for k, v in enumerate(row):
            if v:
                c.label((k + 0.5, -r - 0.5), str(v), pos="center", size="footnotesize",
                        color="series1" if v > 0 else "series2")
