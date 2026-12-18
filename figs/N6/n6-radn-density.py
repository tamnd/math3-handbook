"""N6, Chapter 9, fig:radn-density. The law of U^2 and its density as a derivative.

For U uniform on [0, 1] and X = U^2, F_X(t) = sqrt(t) on [0, 1], and the density is 1/(2 sqrt t). Left: F_X.
Right: the density, with the ratios mu_X(I)/m(I) = (sqrt(b) - sqrt(a)) / (b - a) on the 16 dyadic intervals of
length 2^-4 as steps.

The program checks that each step lies between the density at the two ends of its interval, and that the first
step is 4.
"""

import math

from mhb.figlib import FULL, figure


def dens(t):
    return 1 / (2 * math.sqrt(t))


W = 1 / 16
STEPS = [(k * W, (k + 1) * W, (math.sqrt((k + 1) * W) - math.sqrt(k * W)) / W) for k in range(16)]
assert abs(STEPS[0][2] - 4) < 1e-12
for a, b, r in STEPS[1:]:
    assert dens(b) < r < dens(a)

ALT = ("Two graphs on [0, 1]. Left: the curve square root of t, steep at 0 and flatter near 1. Right: the curve "
       "1 over 2 root t, which goes up to the top of the frame near 0 and falls to 1/2 at t = 1, with 16 steps under "
       "and over it; the first step has height 4.")


@figure("n6-radn-density", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def density(p, q):
    p.axes(0, 1.08, 0, 1.15, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], over=0.06)
    p.function(math.sqrt, 0, 1, n=300, color="accent", width=1.2)
    p.caption = r"$F_X(t) = \sqrt{t}$"
    q.axes(0, 1.08, 0, 4.6, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[1, 2, 3, 4], over=0.06)
    pts = []
    for a, b, r in STEPS:
        pts += [(a, r), (b, r)]
    q.path(pts, color="muted", width=0.9)
    q.function(dens, 1 / 4.5 ** 2 / 4, 1, n=300, color="accent", width=1.2)
    q.caption = r"$\frac{1}{2\sqrt{t}}$ and the ratios, $n = 4$"
