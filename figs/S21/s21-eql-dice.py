"""S21, Chapter 7, fig:eql-dice (01-eql-space.md).

The 36 outcomes of a red die (columns) and a blue die (rows, 1 at the top). The event A, sum 8, is the diagonal of
5 cells from top right to bottom left; the event B, a double, is the other diagonal of 6 cells. They share (4, 4).
"""
from mhb.figlib import FULL, figure

cells = [(r, b) for r in range(1, 7) for b in range(1, 7)]
A = [(r, b) for r, b in cells if r + b == 8]
B = [(r, b) for r, b in cells if r == b]
assert len(cells) == 36 and len(A) == 5 and len(B) == 6 and set(A) & set(B) == {(4, 4)}


def box(r, b):
    """The square of the outcome (r, b): red die along x, blue die down the page."""
    x, y = r - 1, 6 - b
    return [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]


@figure("s21-eql-dice", size=(FULL * 0.5, 2.6), alt="A six by six table of the outcomes of a red die and a blue die. Five shaded cells run from the top right to the bottom left: the outcomes with sum 8. Six cells with circles run from the top left to the bottom right: the doubles. The cell four, four is both shaded and circled.")
def dice(c):
    for r, b in A:
        c.region(box(r, b), color="series1", k=0.6)
    for r, b in cells:
        c.polygon(box(r, b), color="muted", width=0.4)
    for r, b in B:
        c.circle((r - 0.5, 6.5 - b), 0.32, color="series2", width=1.0)
    for k in range(1, 7):
        c.label((k - 0.5, 6), str(k), pos="above", size="footnotesize")
        c.label((0, 6.5 - k), str(k), pos="left", size="footnotesize")
    c.text((3, 6.75), "red die", pos="above", size="footnotesize")
    c.text((-0.75, 3), "blue die", pos="left", size="footnotesize")
    c.label((6, 4.5), "A", pos="right", size="footnotesize")
    c.label((6, 0.5), "B", pos="right", size="footnotesize")
