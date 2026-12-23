"""T5, Chapter 2, fig:lcmp-series. The partial sums of the series of (-3)^n in Z_3 and the discs around 1/4.

Row n is the disc of 1/4 of radius 3^(-n), cut in the three classes modulo 3^(n + 1). The program finds the class of
1/4 and the classes of the partial sums.
"""

from mhb.figlib import FULL, figure, tint

S = [1]
for n in range(1, 8):
    S.append(S[-1] + (-3) ** n)
assert S[:5] == [1, -2, 7, -20, 61]
ROWS = []
for n in range(4):
    m = 3 ** (n + 1)
    quarter = pow(4, -1, m)
    first = quarter % 3 ** n
    cells = [first + j * 3 ** n for j in range(3)]
    assert quarter in cells and all(s % m == quarter for s in S[n:])
    before = S[n - 1] % m if n else None
    assert n == 0 or before in cells and before != quarter
    ROWS.append((cells, quarter, before))
assert [r[1] for r in ROWS] == [1, 7, 7, 61] and [r[0] for r in ROWS][3] == [7, 34, 61]
assert [r[2] for r in ROWS] == [None, 1, 25, 7]

ALT = ("Four bars, each cut into three cells. The cells are 0, 1, 2 modulo 3 with 1 shaded, then 1, 4, 7 modulo 9 "
       "with 7 shaded, then 7, 16, 25 modulo 27 with 7 shaded, then 7, 34, 61 modulo 81 with 61 shaded. In each row "
       "the partial sum with the number of the row and all later ones are in the shaded cell, and the one before "
       "is in another cell. Lines lead from each shaded cell to the bar below.")


@figure("t5-lcmp-series", size=(FULL, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-1.3, 11.2, -6.6, 1.1)
    w = 3.0
    for n, (cells, quarter, before) in enumerate(ROWS):
        y = -1.8 * n
        k = cells.index(quarter)
        c.polygon([(w * k, y), (w * k + w, y), (w * k + w, y + 1), (w * k, y + 1)], fill=tint("accent", 0.7),
                  color=None)
        c.polygon([(0, y), (3 * w, y), (3 * w, y + 1), (0, y + 1)], color="ink", width=0.7)
        for j in (1, 2):
            c.segment((w * j, y), (w * j, y + 1), color="muted", width=0.5)
        c.label((-0.3, y + 0.5), f"n = {n}", pos="left", size="footnotesize", gap=0)
        c.label((3 * w + 0.3, y + 0.5), rf"\text{{mod }} {3 ** (n + 1)}", pos="right", size="footnotesize",
                color="muted", gap=0)
        for j, v in enumerate(cells):
            c.label((w * j + 0.55, y + 0.5), str(v), pos="center", size="footnotesize", color="muted", gap=0)
        c.point((w * k + 1.15, y + 0.5), r=1.7, color="accent")
        c.label((w * k + 1.3, y + 0.5), rf"s_{n}, s_{n + 1}, \ldots", pos="right", size="footnotesize", gap=0)
        if n:
            j = cells.index(before)
            c.point((w * j + 1.15, y + 0.5), r=1.7)
            c.label((w * j + 1.3, y + 0.5), f"s_{n - 1}", pos="right", size="footnotesize", gap=0)
        if n < 3:
            c.construction((w * k, y), (0, y - 0.8))
            c.construction((w * k + w, y), (3 * w, y - 0.8))
