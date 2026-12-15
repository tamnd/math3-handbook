"""S9, Chapter 2, fig:eqr-gcf. The simplest form of 12 : 18. The bars have 12 and 18 small units. Groups of 6 units,
the greatest common factor, make 2 and 3 big boxes, so 12 : 18 is 2 : 3."""

from math import gcd

from mhb.figlib import FULL, figure
from mhb.figlib import tint

A, B = 12, 18
U, H = 0.27, 0.55


@figure("s9-eqr-gcf", size=(FULL, 1.25), alt="A bar of 12 small units and a bar of 18 small units, each cut into big boxes of 6 units: 2 boxes and 3 boxes.")
def gcf(c):
    g = gcd(A, B)
    assert (A // g, B // g) == (2, 3)
    for r, (name, n) in enumerate((("first", A), ("second", B))):
        y = -r * (H + 0.35)
        for k in range(n):
            c.polygon([(k * U, y), ((k + 1) * U, y), ((k + 1) * U, y + H), (k * U, y + H)], color="muted",
                      width=0.4, fill=tint("accent", 0.78) if r == 0 else "white")
        for k in range(n // g):
            c.polygon([(k * g * U, y), ((k + 1) * g * U, y), ((k + 1) * g * U, y + H), (k * g * U, y + H)],
                      color="ink", width=1.2)
        c.text((-0.2, y + H / 2), str(n), pos="left", size="normalsize")
        c.text((n * U + 0.2, y + H / 2), f"{n // g} boxes of {g}", pos="right", size="small")
