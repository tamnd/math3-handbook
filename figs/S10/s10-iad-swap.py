"""S10, Chapter 3, fig:iad-swap. The order of adding does not matter: (a) -2 + 5 and (b) 5 + (-2) end at the same
point 3."""

from mhb.figlib import FULL, figure
from _s10 import dot, signed_line
from s10kit_iad import ladder, tag

U = 0.42


@figure("s10-iad-swap", size=(FULL, 2.2), alt="Two number lines from -4 to 7. On the first, an arrow of -2 from 0 and then an arrow of +5 above it end at 3. On the second, an arrow of +5 and then an arrow of -2 above it end at 3.")
def swap(c):
    ends = []
    for i, (a, b) in enumerate([(-2, 5), (5, -2)]):
        y = -i * 1.25
        X = signed_line(c, -4, 7, unit=U, y=y)
        e = ladder(c, X, 0, [a, b], y=y, step=0.32)
        dot(c, X, 0, y=y, r=2.0, color="ink")
        dot(c, X, e, y=y, r=2.2, hollow=True)
        ends.append(e)
        tag(c, (X(-4) - 0.45, y + 0.2), f"({'ab'[i]})", size="footnotesize")
    assert ends[0] == ends[1] == 3
