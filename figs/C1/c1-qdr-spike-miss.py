"""C1, Chapter 6, fig:qdr-spike-miss. A spike that adaptive Simpson misses.

f(x) = e^(-10^4 (x - 0.3)^2) on [0, 1] has the integral sqrt(pi)/100 = 0.0177. Adaptive Simpson first looks at
the five points 0, 1/4, 1/2, 3/4, 1, where the largest value is e^-25 = 1.4e-11. The two estimates agree, the test
passes at once, and the program returns 4.9e-12 after 5 values, for any tolerance down to 1e-10. The program checks
these numbers with the Python copy of the Go function.
"""

import math

from _qdr import adaptive_simpson
from mhb.figlib import FULL, figure, style


def f(x):
    return math.exp(-1e4 * (x - 0.3) ** 2)


R, CALLS, IV = adaptive_simpson(f, 0, 1, 1e-10)
assert CALLS == 5 and R < 1e-11 and len(IV) == 1
assert abs(f(0.25) / math.exp(-25) - 1) < 1e-12 and abs(math.sqrt(math.pi) / 100 - 0.0177) < 1e-4
XS = [k / 4000 for k in range(4001)]
NODES = [0, 0.25, 0.5, 0.75, 1]

ALT = ("The graph of f over [0, 1]: zero everywhere except a narrow spike of height 1 at x = 0.3. Five accent dots "
       "on the x axis at 0, 1/4, 1/2, 3/4 and 1 mark the points where the program looks; none of them is near the "
       "spike.")


@figure("c1-qdr-spike-miss", size=(FULL * 0.8, 1.8), aspect="auto", alt=ALT)
def spike(c):
    c.axes(0, 1, 0, 1.1, xlabel="x", ylabel="", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 1], origin=(0, 0),
           zero="", over=0.03, grid=True)
    c.curve([(x, f(x)) for x in XS], color="ink", width=style.CURVE)
    for x in NODES:
        c.point((x, f(x)), r=1.9, color="accent")
