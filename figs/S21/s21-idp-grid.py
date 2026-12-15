"""S21, Chapter 9, fig:idp-grid (01-idp-definition.md).

The 36 outcomes of a red die (columns) and a blue die (rows, 1 at the top). The red six is the right column of 6
cells. The sum 7 is a diagonal of 6 cells and the sum 8 a diagonal of 5 cells. The column meets each diagonal in
one cell: (6, 1) and (6, 2). 1/36 = (1/6)(6/36), but 1/36 differs from (1/6)(5/36).
"""
from fractions import Fraction as F

from mhb.figlib import FULL, figure

cells = [(r, b) for r in range(1, 7) for b in range(1, 7)]
A = [(r, b) for r, b in cells if r == 6]
S7 = [(r, b) for r, b in cells if r + b == 7]
S8 = [(r, b) for r, b in cells if r + b == 8]
assert len(A) == 6 and len(S7) == 6 and len(S8) == 5
assert set(A) & set(S7) == {(6, 1)} and set(A) & set(S8) == {(6, 2)}
assert F(1, 36) == F(6, 36) * F(6, 36) and F(1, 36) != F(6, 36) * F(5, 36)


def box(r, b):
    """The square of the outcome (r, b): red die along x, blue die down the page."""
    x, y = r - 1, 6 - b
    return [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]


@figure("s21-idp-grid", size=(FULL * 0.5, 2.6), alt="A six by six table of the outcomes of a red die and a blue die. The right column, the red six, is shaded. Six circled cells run along the diagonal of sum 7, and five cells with small dots run along the diagonal of sum 8. The column meets the sum 7 diagonal in the top right cell and the sum 8 diagonal in the cell below it.")
def grid(c):
    for r, b in A:
        c.region(box(r, b), color="series1", k=0.45)
    for r, b in cells:
        c.polygon(box(r, b), color="muted", width=0.4)
    for r, b in S7:
        c.circle((r - 0.5, 6.5 - b), 0.32, color="series2", width=1.0)
    for r, b in S8:
        c.point((r - 0.5, 6.5 - b), color="series3", r=2.0)
    for k in range(1, 7):
        c.label((k - 0.5, 6), str(k), pos="above", size="footnotesize")
        c.label((0, 6.5 - k), str(k), pos="left", size="footnotesize")
    c.text((3, 6.75), "red die", pos="above", size="footnotesize")
    c.text((-0.75, 3), "blue die", pos="left", size="footnotesize")
    c.label((6, 5.5), r"\text{sum } 7", pos="right", size="footnotesize")
    c.label((6, 4.5), r"\text{sum } 8", pos="right", size="footnotesize")
