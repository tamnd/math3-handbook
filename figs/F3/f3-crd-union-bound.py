"""F3, Chapter 6, fig:crd-union-bound. A union of countably many countable sets, drawn as a grid.

Row n lists the set A_n by an enumeration f_n. The pair (n, k) goes to f_n(k), so the grid omega x omega maps onto the
union. To have the maps f_n at all, one must choose one enumeration for each n, which is countable choice. The program
draws a 5 x 6 corner of the grid and checks that the marked rows are the first five.
"""

from mhb.figlib import FULL, figure, tint

ROWS, COLS = 5, 6
assert ROWS < COLS

ALT = ("A grid of dots with five rows labelled A_0 to A_4 and six columns. The dot in row n and column k is f_n(k), "
       "the k-th element of A_n in the chosen enumeration f_n. At the left end of each row a ring in the accent "
       "colour marks the start of the chosen enumeration f_n. Dots and dashes to the right and upward show that the "
       "grid goes on.")


@figure("f3-crd-union-bound", size=(FULL * 0.6, 2.2), alt=ALT)
def union_bound(c):
    c.rounded_rect(-0.4, -0.4, COLS - 0.6, ROWS - 0.6, 0.1, color="muted", width=0.4, fill=tint("accent", 0.96))
    for n in range(ROWS):
        for k in range(COLS):
            c.point((k, n), r=1.4)
        c.label((-0.4, n), f"A_{n}", pos="left", size="footnotesize")
        c.point((0, n), color="accent", hollow=True, r=3.0)
        c.label((COLS - 0.6, n), r"\cdots", pos="right", size="footnotesize")
    for k in range(1, COLS):
        c.label((k, ROWS - 0.6), r"\vdots", pos="above", size="footnotesize")
    c.label((2, 0), "f_0(2)", pos="above", size="scriptsize")
    c.label((3, 2), "f_2(3)", pos="above", size="scriptsize")
    c.label((0, ROWS - 0.6), r"\text{start of } f_n", pos="above", size="scriptsize", color="accent")
