"""S17, Chapter 12, fig:sgn-box (05-sgn-uses.md).

V(x) = x(16 - 2x)(10 - 2x) on (0, 5). V - 144 = 4(x - 2)^2 (x - 9) <= 0, so the maximum is 144 at x = 2.
V - 112 = 4(x - 1)(x^2 - 12x + 28), so V >= 112 exactly on [1, 6 - 2 sqrt 2] inside (0, 5).
"""
from math import sqrt

from mhb.figlib import WIDE, figure

V = lambda x: x * (16 - 2 * x) * (10 - 2 * x)
r2 = 6 - 2 * sqrt(2)
assert V(2) == 144 and V(1) == 112 and abs(V(r2) - 112) < 1e-9
assert all(abs(V(x) - 144 - 4 * (x - 2) ** 2 * (x - 9)) < 1e-9 for x in (0.5, 1, 3, 4.5))
assert max(V(i / 1000) for i in range(1, 5000)) == 144


@figure("s17-sgn-box", size=(WIDE, 2.6), aspect="auto", alt="The graph of the volume V of the box for x from 0 to 5. It rises from 0 to its top value 144 at x equals 2 and falls back to 0 at 5. It touches the dashed line V equals 144 at x equals 2. It is above the dashed line V equals 112 between x equals 1 and about 3.17, which is marked on the x-axis.")
def box(c):
    c.axes(-0.3, 5.4, -10, 165, xticks=[1, 2, 3, 4, 5], yticks=[40, 80, 112, 144], grid=False, ylabel="V")
    c.function(V, 0, 5, color="series1")
    for lev in (112, 144):
        c.segment((0, lev), (5.2, lev), color="muted", width=0.5, dash="dashed")
    c.segment((1, 0), (r2, 0), color="series1", width=2.4)
    for x in (1, r2):
        c.point((x, 0), color="series1", r=2.2)
        c.segment((x, 0), (x, V(x)), color="muted", width=0.4, dash="dotted")
    c.point((2, 144), color="ink", r=2.0)
    c.label((r2, 0), "6 - 2\\sqrt{2}", pos="below", size="scriptsize", gap=10)
