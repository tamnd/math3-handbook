"""P7, Chapter 7, fig:dnkc-cube-root. The roots of the mean square errors in 500 simulated samples from N(0, 1), as computed
and checked by the test TestCenter in examples/P7/empproc, with lines of the slopes -1/3 and -1/2 through their middle.
"""

import math

from mhb.figlib import WIDE, figure

SIZES = [100, 300, 1000, 3000, 10000]
CENTER = [0.2246, 0.1547, 0.1068, 0.0722, 0.0492]
MEDIAN = [0.1241, 0.0715, 0.0374, 0.0237, 0.0128]
X = [math.log10(n) for n in SIZES]


def fit(errors, slope):
    """The height at x = 0 of the line with this slope through the middle of the points."""
    ys = [math.log10(e) for e in errors]
    b = sum(ys) / len(ys) - slope * sum(X) / len(X)
    assert max(abs(y - b - slope * x) for x, y in zip(X, ys)) < 0.03
    return b


HIGH, LOW = fit(CENTER, -1 / 3), fit(MEDIAN, -1 / 2)
Y = [0.01, 0.03, 0.1, 0.3]
ALT = ("Five filled points lie near a solid line that falls slowly, from 0.22 at 100 values to 0.05 at 10,000 values. Five open "
       "points lie near a dashed line that falls faster, from 0.12 to 0.013.")


@figure("p7-dnkc-cube-root", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def cube_root(c):
    y0 = math.log10(0.008)
    c.axes(1.8, 4.2, y0, math.log10(0.35), xlabel="n", ylabel="", xticks=[2, 3, 4], xticklabels=["100", "1000", "10{,}000"],
           yticks=[math.log10(y) for y in Y], yticklabels=[f"{y:g}" for y in Y], over=0.06, zero="", origin=(1.8, y0))
    c.segment((1.9, HIGH - 1.9 / 3), (4.1, HIGH - 4.1 / 3), color="ink", width=0.6)
    c.segment((1.9, LOW - 0.95), (4.1, LOW - 2.05), color="ink", width=0.6, dash="dashed")
    for x, e, m in zip(X, CENTER, MEDIAN):
        c.point((x, math.log10(e)), color="accent", r=2.0)
        c.point((x, math.log10(m)), color="accent", r=2.0, hollow=True)
