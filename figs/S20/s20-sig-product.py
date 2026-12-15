"""S20, Chapter 6, fig:sig-product (03-sig-rules.md).

A 3 by 3 grid. Row i is labelled a_i on the left and column j is labelled b_j on top; the cell holds a_i b_j. The
three diagonal cells (i = j) are dark: they are the terms of sum_{k=1}^{3} a_k b_k. With a = b = (1, 2, 3) the grid
adds up to 36 and the diagonal to 14.
"""
from mhb.figlib import FULL, figure

v = [1, 2, 3]
assert sum(v) ** 2 == 36 == sum(x * y for x in v for y in v) and sum(x * x for x in v) == 14


@figure("s20-sig-product", size=(FULL * 0.75, 2.4), alt="A grid of 3 by 3 cells. The rows are labelled a1, a2, a3 and the columns b1, b2, b3. Each cell holds the product of its row and column label. The three cells on the diagonal, a1 b1, a2 b2 and a3 b3, are dark; the other six cells are light.")
def product(c):
    for i in range(3):
        for j in range(3):
            x, y = 1.2 * j, -0.8 * i
            c.region([(x, y), (x + 1.2, y), (x + 1.2, y - 0.8), (x, y - 0.8)], color="accent",
                     k=0.45 if i == j else 0.9, edge="ink", width=0.5)
            c.label((x + 0.6, y - 0.4), f"a_{i + 1} b_{j + 1}", pos="center", size="small")
        c.label((-0.1, -0.8 * i - 0.4), f"a_{i + 1}", pos="left", size="small")
        c.label((1.2 * i + 0.6, 0.1), f"b_{i + 1}", pos="above", size="small")
    c.text((3.8, -0.8), "9 cells: the product", pos="right", size="small")
    c.text((3.8, -1.6), "3 dark cells: $\\sum a_k b_k$", pos="right", size="small")
