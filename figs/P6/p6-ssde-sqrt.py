"""P6, Chapter 5, fig:ssde-sqrt. Many solutions of x' = |x|^{1/2} from x(0) = 0.

The solution 0 and the solutions x_c(t) = (t - c)^2/4 for t >= c, and 0 before, for c = 0, 0.5, 1, 1.5, 2 on [0, 3].
The program checks x_c' = x_c^{1/2} by central differences, and that the point (t, y) lies on x_c with c = t - 2 y^{1/2}.
"""

import math

from mhb.figlib import figure

CS = (0, 0.5, 1, 1.5, 2)


def xc(c, t):
    return (t - c) ** 2 / 4 if t >= c else 0.0


for c in CS:
    for t in (c + 0.3, c + 0.7, 2.9):
        if t > c:
            d = (xc(c, t + 1e-6) - xc(c, t - 1e-6)) / 2e-6
            assert abs(d - math.sqrt(xc(c, t))) < 1e-6
for t, y in ((2.0, 0.5), (3.0, 1.0), (1.2, 0.1)):
    assert abs(xc(t - 2 * math.sqrt(y), t) - y) < 1e-12
assert xc(0, 3) == 2.25

ALT = ("A thick flat line along the time axis from 0 to 3, and five thin parabolic arcs that leave it at the times "
       "0, 0.5, 1, 1.5 and 2 and rise to the right; the arc that leaves at 0 reaches 2.25 at the time 3, and the "
       "one that leaves at 2 reaches 0.25.")

COLORS = ("series1", "series2", "series3", "series4", "series5")


@figure("p6-ssde-sqrt", size=(4.5, 2.4), aspect="auto", alt=ALT)
def sqrt_solutions(c):
    c.axes(0, 3, 0, 2.4, xlabel="t", ylabel="x", xticks=[0.5, 1, 1.5, 2, 2.5, 3], yticks=[1, 2], over=0.12)
    for s, color in zip(CS, COLORS):
        n = 120
        pts = [(round(s + (3 - s) * i / n, 4), round(xc(s, s + (3 - s) * i / n), 4)) for i in range(n + 1)]
        c.curve(pts, color=color, width=0.7)
    c.path([(0, 0), (3, 0)], color="ink", width=1.6)
