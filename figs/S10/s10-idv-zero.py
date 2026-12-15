"""S10, Chapter 6, fig:idv-zero. Multiplying by 0 sends every number to 0. So no number c has c x 0 = 5, and the
quotient 5 / 0 has no value."""

from mhb.figlib import FULL, figure
from _s10 import dot, signed_line

U = 0.42
CS = [-3, -2, -1, 1, 2, 3]


@figure("s10-idv-zero", size=(FULL, 2.2), alt="Two number lines from -4 to 6. Arrows go from the numbers -3, -2, -1, 1, 2 and 3 on the upper line all to 0 on the lower line. The number 5 on the lower line is marked with a hollow dot and no arrow reaches it.")
def zero(c):
    y1, y0 = 1.3, 0.0
    X = signed_line(c, -4, 6, unit=U, y=y1)
    signed_line(c, -4, 6, unit=U, y=y0)
    for v in CS:
        assert v * 0 == 0
        c.path([(X(v), y1 - 0.25), (X(0), y0 + 0.12)], color="accent", width=0.6, arrow="->")
        dot(c, X, v, y=y1, r=2.0)
    dot(c, X, 0, y=y0)
    dot(c, X, 5, y=y0, hollow=True)
    c.label((X(-3.2), (y0 + y1) / 2), r"\times 0", pos="left", size="small", color="accent")
    c.text((X(5), y0 + 0.2), "no arrow", pos="above", size="scriptsize")
