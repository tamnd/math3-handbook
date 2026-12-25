"""N13, Chapter 7, fig:hbm-opening. The logarithm on (0, 1) and on (0, 1/8) with its mean.

The mean over (0, r) is log r - 1, and the mean distance from it is 2/e for both intervals. The program checks both numbers by
the midpoint rule after the substitution x = r s^3, and prints them as in the text: -1, -3.0794 and 0.7358.
"""

import math

from mhb.figlib import FULL, figure

N = 200000


def integral(g, r):
    return sum(g(r * ((i + 0.5) / N) ** 3) * 3 * ((i + 0.5) / N) ** 2 for i in range(N)) / N


for r in (1, 1 / 8):
    m = integral(math.log, r)
    assert abs(m - (math.log(r) - 1)) < 1e-6
    d = integral(lambda x: abs(math.log(x) - m), r)
    assert abs(d - 2 / math.e) < 1e-6 and f"{d:.4f}" == "0.7358"
assert f"{math.log(1 / 8) - 1:.4f}" == "-3.0794"

ALT = ("Two panels with the same curve, which rises from minus infinity at the left end. In the left panel the "
       "interval is (0, 1) and a dashed line at -1 is the mean. In the right panel the interval is (0, 1/8) and the "
       "mean is -3.08. The region between the curve and the line is gray and has the same form and height in both "
       "panels, but is drawn half as wide on the right.")


@figure("n13-hbm-opening", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", ratios=(1, 1), alt=ALT)
def opening(left, right):
    for c, r, tex in ((left, 1, "1"), (right, 1 / 8, r"\tfrac18")):
        top, m = math.log(r), math.log(r) - 1
        a = r * math.exp(-4.5)
        xs = [a * (r / a) ** (i / 120) for i in range(121)]
        c.region([(0, m), (0, top - 4.5)] + [(x, math.log(x)) for x in xs] + [(r, m)], color="ink", k=0.85)
        c.axes(0, r, top - 4.5, max(top, 0) if r == 1 else top + 0.2, xlabel="x", ylabel="", xticks=[r], xticklabels=[tex],
               yticks=[-4, -3, -2, -1] if r == 1 else [-6, -5, -4, -3], origin=(0, top - 4.5), zero="", over=0.2)
        c.path([(0, m), (r, m)], color="ink", width=0.9, dash="dashed")
        c.curve([(x, math.log(x)) for x in xs], color="accent", width=1.3)
        c.label((r, m), "-1" if r == 1 else "-3.08", pos="below left", size="scriptsize", gap=3)
    left.caption = r"$\log x$ on $(0, 1)$"
    right.caption = r"$\log x$ on $(0, \frac18)$"
