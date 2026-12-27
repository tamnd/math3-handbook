"""P2, Chapter 5, fig:cint-stabilize (05-cint-wald.md). The standard deviations of phat and of arcsin sqrt(phat).

For n = 30 both standard deviations are exact: sqrt(p(1-p)/30) for phat, and for arcsin sqrt(phat) the standard
deviation of g(X/30) under the binomial law, summed over the 31 counts. The program asserts that the second stays
within 0.012 of 1/(2 sqrt 30) = 0.091 for 0.2 <= p <= 0.8, while the first varies from 0.073 to 0.091 there.
"""

import math

from mhb.figlib import FULL, figure, style

N = 30
LINE = 1 / (2 * math.sqrt(N))


def sd_phat(p):
    return math.sqrt(p * (1 - p) / N)


def sd_arcsine(p):
    probs = [math.comb(N, k) * p ** k * (1 - p) ** (N - k) for k in range(N + 1)]
    g = [math.asin(math.sqrt(k / N)) for k in range(N + 1)]
    m = sum(w * x for w, x in zip(probs, g))
    return math.sqrt(sum(w * (x - m) ** 2 for w, x in zip(probs, g)))


assert abs(LINE - 0.0913) < 1e-4
for i in range(61):
    p = 0.2 + 0.01 * i
    assert abs(sd_arcsine(p) - LINE) < 0.012
assert round(sd_phat(0.2), 3) == 0.073

ALT = ("Two curves against p from 0 to 1. The standard deviation of p hat is an arch that is 0 at both ends and "
       "highest, 0.091, at one half. The standard deviation of arcsin of the square root of p hat stays close to a "
       "dashed horizontal line at 0.091 in the middle of the range, rises to about 0.12 near p equal to 0.04 and "
       "0.96, and falls steeply at the ends.")


@figure("p2-cint-stabilize", size=(FULL, 2.0), aspect="auto", alt=ALT)
def stabilize(a):
    a.axes(0, 1, 0, 0.11, xlabel="p", ylabel="", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0.05, LINE],
           yticklabels=["0.05", "0.091"], zero="0", over=0.02)
    a.segment((0, LINE), (1, LINE), color="ink", width=style.CTRL, dash="dashed")
    a.function(sd_phat, 0, 1, n=300, color="muted", width=style.CURVE)
    a.function(sd_arcsine, 0.002, 0.998, n=300, color="accent", width=style.CURVE)
    a.label((0.12, sd_phat(0.12)), r"\operatorname{sd}(\hat p)", pos="below right", size="footnotesize",
            color="muted")
    a.label((0.8, 0.1), r"\operatorname{sd}(\arcsin\sqrt{\hat p})", pos="above", size="footnotesize",
            color="accent")
