"""P3, Chapter 3, fig:indep-generators. Two dice: product events and the π-system of rectangles.

The 36 outcomes (x, y) of two fair dice. (a) The event {X in {2, 5}} ∩ {Y in {1, 3, 4}}: the columns of the first
event and the rows of the second are tinted, and the 6 cells where they cross are in the accent, so its probability
is 6/36 = (2/6)(3/6). (b) The π-system of the rectangles {X <= i} ∩ {Y <= j}, drawn for (i, j) = (2, 2), (4, 3) and
(6, 5): the intersection of two of them is again one of them, and their probabilities are (i/6)(j/6). The program
checks both products by counting cells.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

A, B = {2, 5}, {1, 3, 4}
cells = [(x, y) for x in range(1, 7) for y in range(1, 7)]
assert Fr(sum(x in A and y in B for x, y in cells), 36) == Fr(len(A), 6) * Fr(len(B), 6)
RECTS = [(2, 2), (4, 3), (6, 5)]
for i, j in RECTS:
    assert Fr(sum(x <= i and y <= j for x, y in cells), 36) == Fr(i, 6) * Fr(j, 6)

ALT = ("Two panels, each a six by six grid of cells for the two dice. (a) Columns 2 and 5 and rows 1, 3 and 4 "
       "are lightly tinted, and the six cells where they cross are in the accent. (b) Three nested rectangles "
       "from the corner (1, 1): up to (2, 2), up to (4, 3) and up to (6, 5), drawn with thick outlines.")


def grid(c):
    for k in range(7):
        c.segment((k, 0), (k, 6), color="muted", width=0.4)
        c.segment((0, k), (6, k), color="muted", width=0.4)
    for k in range(1, 7):
        c.label((k - 0.5, 0), str(k), pos="below", size="footnotesize", gap=2)
        c.label((0, k - 0.5), str(k), pos="left", size="footnotesize", gap=2)
    c.text((3, -0.95), "$X$", size="footnotesize")
    c.text((-0.95, 3), "$Y$", size="footnotesize")


def cell(c, x, y, color, k):
    c.region([(x - 1, y - 1), (x, y - 1), (x, y), (x - 1, y)], color=color, k=k)


@figure("p3-indep-generators", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def generators(a, b):
    for x in A:
        for y in range(1, 7):
            cell(a, x, y, "accent", 0.18)
    for y in B:
        for x in range(1, 7):
            if x not in A:
                cell(a, x, y, "accent", 0.18)
    for x in A:
        for y in B:
            cell(a, x, y, "accent", 0.75)
    grid(a)
    a.caption = r"$\{X \in \{2, 5\}\} \cap \{Y \in \{1, 3, 4\}\}$"
    for (i, j), k in zip(RECTS[::-1], (0.15, 0.35, 0.6)):
        b.region([(0, 0), (i, 0), (i, j), (0, j)], color="accent", k=k)
    grid(b)
    for i, j in RECTS:
        b.path([(0, j), (i, j), (i, 0)], color="accent", width=1.3)
        b.label((i, j), f"({i}, {j})", pos="above right", size="footnotesize", gap=1)
    b.caption = r"$\{X \le i\} \cap \{Y \le j\}$"
