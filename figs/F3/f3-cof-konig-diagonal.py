"""F3, Chapter 8, fig:cof-konig-diagonal. The diagonal point of König's theorem for a finite family.

Take κ = (1, 2, 2) and λ = (2, 3, 3). The sum has 5 elements, in three pieces, and a map f sends each to a tuple of
the product. The program builds the tuple d of alg:cof-konig-finite: entry i is the least value below λ_i that no
tuple of piece i has in place i. It checks that d differs from each row, in the column of the row's piece.
"""

from mhb.figlib import FULL, figure, tint

KAPPA, LAMBDA = [1, 2, 2], [2, 3, 3]
ROWS = [(0, [0, 2, 1]), (1, [1, 0, 2]), (1, [0, 1, 0]), (2, [1, 1, 0]), (2, [0, 2, 1])]
assert [sum(1 for p, _ in ROWS if p == i) for i in range(3)] == KAPPA
assert all(t[k] < LAMBDA[k] for _, t in ROWS for k in range(3))
D = []
for i in range(3):
    used = {t[i] for p, t in ROWS if p == i}
    D.append(min(v for v in range(LAMBDA[i]) if v not in used))
assert D == [1, 2, 2]
assert all(t[p] != D[p] for p, t in ROWS) and all(t != D for _, t in ROWS)

ALT = ("A table with five rows and three columns. The rows are the images of the five elements of the sum: one from "
       "piece 0, two from piece 1 and two from piece 2. The rows are 0 2 1, 1 0 2, 0 1 0, 1 1 0 and 0 2 1. The block of "
       "piece i in column i is shaded. Below the table, the new row d is 1 2 2. In each shaded block, d differs from "
       "each entry.")


@figure("f3-cof-konig-diagonal", size=(FULL * 0.6, 2.6), alt=ALT)
def konig_diagonal(c):
    w, h = 0.6, 0.38
    for i in range(3):
        rows = [r for r, (p, _) in enumerate(ROWS) if p == i]
        top, bot = -h * rows[0], -h * (rows[-1] + 1)
        c.rounded_rect(w * i, bot, w * (i + 1), top, 0.04, color="accent", width=0.4, fill=tint("accent", 0.85))
        c.label((-0.15, (top + bot) / 2), rf"\text{{piece }} {i}", pos="left", size="scriptsize")
        c.label((w * i + w / 2, 0.05), rf"\lambda_{i} = {LAMBDA[i]}", pos="above", size="scriptsize")
    for r, (_, t) in enumerate(ROWS):
        for k in range(3):
            c.label((w * k + w / 2, -h * r - h / 2), str(t[k]), pos="center", size="footnotesize")
    c.polyline([(0, -h * 5 - 0.12), (3 * w, -h * 5 - 0.12)], color="muted", width=0.5)
    for k in range(3):
        c.label((w * k + w / 2, -h * 5 - 0.42), str(D[k]), pos="center", size="footnotesize", color="accent")
    c.label((-0.15, -h * 5 - 0.42), "d", pos="left", size="footnotesize", color="accent")
