"""S10, Chapter 1, fig:bz-order. Order on the number line: -7 is to the left of -2, so -7 < -2. The numbers get
smaller to the left and larger to the right."""

from mhb.figlib import FULL, figure
from _s10 import dot, signed_line

U = 0.42
A, B = -7, -2


@figure("s10-bz-order", size=(FULL, 1.3), alt="A number line from -8 to 3 with dots at -7 and -2. An arrow to the left says smaller and an arrow to the right says larger.")
def order(c):
    assert A < B
    X = signed_line(c, -8, 3, unit=U)
    dot(c, X, A, label=r"-7")
    dot(c, X, B, label=r"-2")
    y = 0.62
    c.path([(X(-4.5), y), (X(-8), y)], color="muted", width=0.8, arrow="->")
    c.path([(X(-0.5), y), (X(3), y)], color="muted", width=0.8, arrow="->")
    c.text((X(-8), y + 0.05), "smaller", pos="above right", size="footnotesize")
    c.text((X(3), y + 0.05), "larger", pos="above left", size="footnotesize")
