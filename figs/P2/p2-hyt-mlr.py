"""P2, Chapter 6, fig:hyt-mlr (04-hyt-ump.md). Likelihood ratios of the binomial law increase in the count.

For X binomial with n = 10, the ratio p_theta(x) / p_{0.5}(x) = (2 theta)^x (2 (1 - theta))^(10 - x) is drawn on a
log10 scale for theta = 0.6, 0.7 and 0.8. Each is increasing in x, as the family has a monotone likelihood ratio in
x. The program asserts the monotonicity and the ratio 110.0 at theta = 0.8 and x = 10.
"""

import math

from mhb.figlib import FULL, figure, style

THETAS = (0.6, 0.7, 0.8)


def ratio(t, x):
    return (2 * t) ** x * (2 * (1 - t)) ** (10 - x)


for t in THETAS:
    assert all(ratio(t, x + 1) > ratio(t, x) for x in range(10))
assert round(ratio(0.8, 10), 1) == 110.0

ALT = ("The logarithm base 10 of the likelihood ratio against the count x from 0 to 10, for theta 0.6, 0.7 and 0.8. "
       "Each set of points lies on a rising straight line through height 0 near the middle. The line for 0.8 is the "
       "steepest, from about -4 at x = 0 to about 2 at x = 10.")


@figure("p2-hyt-mlr", size=(FULL, 2.1), aspect="auto", alt=ALT)
def mlr(a):
    a.axes(0, 10, -4.5, 2.5, xlabel="x", ylabel="", xticks=[0, 2, 4, 6, 8, 10], yticks=[-4, -2, 0, 2],
           yticklabels=["10^{-4}", "10^{-2}", "1", "10^{2}"], origin=(0, -4.5), zero="", over=0.3)
    a.segment((0, 0), (10, 0), color="muted", width=style.CONSTR, dash="dashed")
    for i, t in enumerate(THETAS):
        col = f"series{i + 1}"
        pts = [(x, math.log10(ratio(t, x))) for x in range(11)]
        a.path(pts, color=col, width=style.CONSTR, dash=style.SERIES_DASH[i])
        for p in pts:
            a.point(p, color=col, r=1.4)
        y = 2.2 - 0.75 * i
        a.segment((0.4, y), (1.1, y), color=col, width=style.CURVE, dash=style.SERIES_DASH[i])
        a.label((1.2, y), rf"\theta = {t}", pos="right", size="footnotesize", color=col)
