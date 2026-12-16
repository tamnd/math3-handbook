"""P2, Chapter 6, fig:hyt-two-sided (04-hyt-ump.md). No two-sided test is best on both sides.

For a z statistic with mean delta, the upper test rejects when Z > 1.645, the lower test when Z < -1.645, and the
two-sided test when |Z| > 1.960; all have size 0.05 at delta = 0. Their powers are Phi(delta - 1.645),
Phi(-delta - 1.645) and Phi(delta - 1.960) + Phi(-delta - 1.960). The program asserts the powers 0.804 and 0.705 of
the upper and the two-sided test at delta = 2.5.
"""

import math

from mhb.figlib import FULL, figure, style

Z1, Z2 = 1.6448536, 1.9599640


def Phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def up(d):
    return Phi(d - Z1)


def down(d):
    return Phi(-d - Z1)


def two(d):
    return Phi(d - Z2) + Phi(-d - Z2)


assert round(up(2.5), 3) == 0.804 and round(two(2.5), 3) == 0.705
assert abs(two(0) - 0.05) < 1e-6 and abs(up(0) - 0.05) < 1e-6

ALT = ("Three power curves against delta from -4 to 4. The upper test rises from 0 on the left to 1 on the right; the "
       "lower test does the opposite; the two-sided test is U-shaped with its minimum 0.05 at delta = 0. All three pass "
       "through 0.05 at 0. On each side one one-sided test lies above the two-sided curve.")


@figure("p2-hyt-two-sided", size=(FULL, 2.1), aspect="auto", alt=ALT)
def two_sided(a):
    a.axes(-4, 4, 0, 1, xlabel=r"\delta", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.5, 1], zero="",
           over=0.06)
    a.segment((-4, 0.05), (4, 0.05), color="muted", width=style.CONSTR, dash="dashed")
    a.label((-3.0, 0.05), "0.05", pos="above", size="footnotesize", color="muted")
    for i, (f, name) in enumerate(((up, "upper"), (down, "lower"), (two, "two-sided"))):
        col = f"series{i + 1}"
        a.function(f, -4, 4, n=300, color=col, width=style.CURVE, dash=style.SERIES_DASH[i])
        y = 0.97 - 0.11 * i
        a.segment((0.25, y), (0.75, y), color=col, width=style.CURVE, dash=style.SERIES_DASH[i])
        a.label((0.85, y), name, pos="right", size="footnotesize", color=col, math=False)
