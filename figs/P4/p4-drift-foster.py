"""P4, Chapter 3, fig:drift-foster. The drift of V(x) = x and of V(x) = x^2 for the queue at rho = 0.8.

The queue is X' = max(X - 1, 0) + A with Poisson arrivals of mean rho. Panel (a): the drift of x is rho = 0.8 at 0
and rho - 1 = -0.2 at every x >= 1. Panel (b): the drift of x^2 is rho + rho^2 = 1.44 at 0 and
-2(1 - rho) x + 1 - rho + rho^2 = 0.84 - 0.4 x at x >= 1, which is at most -1 for x >= 5. The set F is shaded, {0} in
(a) and {0, ..., 4} in (b). The program computes the drifts from the Poisson probabilities and checks the formulas.
"""

import math

from mhb.figlib import FULL, figure

RHO, TOP = 0.8, 12
P = [math.exp(-RHO) * RHO ** k / math.factorial(k) for k in range(60)]


def drift(v, x):
    return sum(p * (v(max(x - 1, 0) + a) - v(x)) for a, p in enumerate(P))


D1 = [drift(lambda t: t, x) for x in range(TOP + 1)]
D2 = [drift(lambda t: t * t, x) for x in range(TOP + 1)]
assert abs(D1[0] - 0.8) < 1e-12 and all(abs(d + 0.2) < 1e-12 for d in D1[1:])
assert abs(D2[0] - 1.44) < 1e-12 and all(abs(D2[x] - (0.84 - 0.4 * x)) < 1e-9 for x in range(1, TOP + 1))
assert D2[4] > -1 >= D2[5]

ALT = ("Two panels with dots at the states 0 to 12. (a) The dot at 0 is at the height 0.8 in a shaded strip, and all "
       "other dots are at the height -0.2. (b) The dot at 0 is at 1.44, and from 1 on the dots fall along a line, "
       "from 0.44 at 1 to about -4 at 12; the states 0 to 4 are shaded, and from 5 on the dots are "
       "below the dashed level -1.")


@figure("p4-drift-foster", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def foster(a, b):
    for c, d, lo, hi, yt, last, level, over in ((a, D1, -0.5, 1, [-0.5, 0.5, 1], 0, -0.2, 0.12),
                                                (b, D2, -4.2, 2, [-4, -2, 2], 4, -1, 0.5)):
        c.region([(-0.5, lo), (last + 0.5, lo), (last + 0.5, hi), (-0.5, hi)], color="series3", k=0.85)
        c.axes(0, TOP, lo, hi, xlabel="", ylabel="", xticks=[4, 8, 12], yticks=yt, over=over, origin=(0, 0),
               zero="")
        c.label((TOP + over, 0), "x", pos="above", gap=3)
        c.path([(last + 0.5, level), (TOP, level)], color="muted", width=0.5, dash="dashed")
        for x, y in enumerate(d):
            c.point((float(x), float(y)), color="series1", r=1.6)
        c.label((last + 0.5, hi), r"F", pos="below left" if last else "below right", color="series3",
                size="footnotesize")
    a.label((8, -0.2), r"\rho - 1", pos="below", size="footnotesize")
    b.label((8.6, -1), r"-1", pos="above", size="footnotesize")
    a.caption = r"drift of $x$"
    b.caption = r"drift of $x^2$"
