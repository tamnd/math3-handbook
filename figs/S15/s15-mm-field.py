"""S15, Chapter 10, fig:mm-field (02-mm-fences.md).

A rectangular field of the best shape, 20 m by 30 m, split into two parts by one inner fence. The three fences of
length x are parallel; the two sides of length y are at right angles to them.
"""
from mhb.figlib import WIDE, figure

X, Y = 2.0, 3.0  # drawn in units of 10 m: x = 20, y = 30
assert 3 * 20 + 2 * 30 == 120


@figure("s15-mm-field", size=(WIDE, 2.0), alt="A rectangle wider than tall, divided by one vertical inner fence into two equal parts. The three vertical fences are labelled x and the two horizontal sides are labelled y.")
def field(c):
    c.polygon([(0, 0), (Y, 0), (Y, X), (0, X)], color="accent", width=1.4)
    c.segment((Y / 2, 0), (Y / 2, X), color="accent", width=1.4)
    for xx in (0, Y / 2, Y):
        c.label((xx, X / 2), "x", pos="left" if xx == 0 else "right")
    c.label((Y / 4, 0), "y/2", pos="below", size="footnotesize")
    c.label((3 * Y / 4, 0), "y/2", pos="below", size="footnotesize")
    c.label((Y / 2, X), "y", pos="above")
