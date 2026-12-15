"""S15, Chapter 3, fig:poly-volume.

The graph of V = 4x^3 - 100x^2 + 600x for 0 <= x <= 10, drawn with V / 100 on the vertical axis, with the dots of
the table at x = 0..10; the dot at x = 4 is marked. The top of the curve is near x = 3.92.
"""
import math

from mhb.figlib import WIDE, figure, style


def V(x):
    return 4 * x ** 3 - 100 * x ** 2 + 600 * x


TABLE = [0, 504, 832, 1008, 1056, 1000, 864, 672, 448, 216, 0]
assert [V(x) for x in range(11)] == TABLE
assert all(V(x) == x * (30 - 2 * x) * (20 - 2 * x) for x in range(11))
XTOP = (200 - math.sqrt(200 ** 2 - 4 * 12 * 600)) / 24
assert 3.9 < XTOP < 3.95 and V(XTOP) > V(4) > V(3)
S = 400.0  # the vertical scale: one unit is 400 cm^3


@figure("s15-poly-volume", size=(WIDE, 1.9), alt="A curve rises from the origin to a top of about 1056 near x = 4 and falls back to 0 at x = 10. Eleven dots on the curve show the values of the table. The dot at x = 4 is marked.")
def volume(c):
    c.axes(0, 10.6, 0, 1150 / S, xticks=range(1, 11), yticks=[k / S for k in (400, 800)],
           yticklabels=["400", "800"], ylabel="V")
    c.function(lambda x: V(x) / S, 0, 10, n=300, color="accent")
    for x, v in enumerate(TABLE):
        c.point((x, v / S), color="accent" if x == 4 else "ink", r=2.2 if x == 4 else 1.5)
    c.segment((4, 0), (4, V(4) / S), color="muted", width=style.CONSTR, dash="dashed")
    c.label((4, V(4) / S), "(4,\\,1056)", pos="above right", size="footnotesize", color="accent")
