"""S20, Chapter 6, fig:sig-add (03-sig-rules.md).

Five columns of unit cells (one cell is 0.42 by 0.42). Column k has k dark cells (a_k = k) and 2 light cells on top
(b_k = 2). The cells are 15 dark and 10 light, 25 in all.
"""
from mhb.figlib import FULL, figure

S = 0.42
a = [1, 2, 3, 4, 5]
b = [2] * 5
assert sum(a) == 15 and sum(b) == 10 and sum(x + y for x, y in zip(a, b)) == 25


@figure("s20-sig-add", size=(FULL * 0.85, 2.0), alt="Five columns of small squares. Column k has k dark squares at the bottom and 2 light squares on top, so the columns have 3, 4, 5, 6 and 7 squares. The dark squares make 15, the light squares make 10, and all the squares make 25.")
def add(c):
    for i in range(5):
        x = 1.0 * i
        for j in range(a[i] + b[i]):
            dark = j < a[i]
            c.region([(x, j * S), (x + S * 1.6, j * S), (x + S * 1.6, (j + 1) * S), (x, (j + 1) * S)],
                     color="accent", k=0.45 if dark else 0.88, edge="muted", width=0.4)
        c.label((x + 0.8 * S, 0), f"k = {i + 1}", pos="below", size="footnotesize")
    c.text((5.3, 2.4), "light: $\\sum b_k = 10$", pos="right", size="small")
    c.text((5.3, 1.6), "dark: $\\sum a_k = 15$", pos="right", size="small")
    c.text((5.3, 0.8), "all: $\\sum (a_k + b_k) = 25$", pos="right", size="small")
