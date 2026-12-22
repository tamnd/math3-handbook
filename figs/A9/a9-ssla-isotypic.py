"""A9, Chapter 5, fig:ssla-isotypic. sl_3 as a module of the sl_2 in its top left corner, cut into isotypic components.

The program computes the eigenvalues of ad h on the matrix units and the numbers n_m = dim V_m - dim V_{m+2}.
"""

from collections import Counter

from mhb.figlib import FULL, figure, tint

D = (1, -1, 0)                                            # h = diag(1, -1, 0)
UNITS = {(i + 1, j + 1): D[i] - D[j] for i in range(3) for j in range(3) if i != j}
DIM = Counter(UNITS.values())
DIM[0] += 2                                               # the diagonal matrices of trace 0
MULT = {m: DIM[m] - DIM[m + 2] for m in range(3)}
assert MULT == {2: 1, 1: 2, 0: 1}

ROWS = [("band", 3, r"V(2)", [[(2, "E_{12}"), (0, "h"), (-2, "E_{21}")]]),
        ("band", 4, r"V(1) \oplus V(1)", [[(1, "E_{13}"), (-1, "E_{23}")], [(1, "E_{32}"), (-1, "E_{31}")]]),
        ("band", 1, r"V(0)", [[(0, "z")]])]
for _, d, _, rows in ROWS:
    assert sum(len(r) for r in rows) == d
    for r in rows:
        for w, name in r:
            if name[0] == "E":
                assert UNITS[(int(name[3]), int(name[4]))] == w

ALT = ("Columns for the eigenvalues -2 to 2 of h. In the first shaded band E_21, h and E_12 stand at -2, 0 and 2. In the "
       "second band E_23 and E_13 stand at -1 and 1, and below them E_31 and E_32 at -1 and 1. In the third band one dot "
       "z stands at 0. The bands are named V(2), V(1) plus V(1), and V(0).")
SX = 0.72


@figure("a9-ssla-isotypic", size=(FULL, 2.5), alt=ALT)
def isotypic(c):
    y = 0.0
    for k in range(-2, 3):
        c.label((k * SX, 0.06), str(k), pos="above", size="footnotesize")
    c.label((-2 * SX - 0.35, 0.06), "h:", pos="above", size="footnotesize")
    for _, _, name, rows in ROWS:
        h = 0.42 * len(rows)
        c.rounded_rect(-2 * SX - 0.4, y - h, 2 * SX + 0.4, y, 0.05, fill=tint("accent", 0.86), color="accent", width=0.5)
        c.label((2 * SX + 0.48, y - h / 2), name, pos="right", size="footnotesize")
        for i, r in enumerate(rows):
            yy = y - 0.42 * i - 0.27
            c.segment((r[0][0] * SX, yy), (r[-1][0] * SX, yy), color="muted", width=0.6)
            for w, t in r:
                c.point((w * SX, yy), color="ink")
                c.label((w * SX, yy), t, pos="above", size="footnotesize", gap=3)
        y -= h + 0.09
