"""P7, Chapter 1, fig:smod-mean-map. The log-normalizer and the mean map of the Poisson family without the value 0.

A(eta) = ln(exp(e^eta) - 1) and A'(eta) = L / (1 - e^{-L}) with L = e^eta. The program solves A'(eta) = 2.5 by bisection,
finds 0.8027, and compares the slope of the drawn tangent and the derivative of A with difference quotients.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def A(e):
    return math.log(math.expm1(math.exp(e)))


def mean(e):
    lam = math.exp(e)
    return lam / -math.expm1(-lam)


lo, hi = -2.0, 3.0
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if mean(mid) < 2.5 else (lo, mid)
ROOT = lo
assert abs(ROOT - 0.8027) < 5e-5 and abs(math.exp(ROOT) - 2.231612) < 5e-7
for e in np.linspace(-3, 1.5, 19):
    assert abs((A(e + 1e-5) - A(e - 1e-5)) / 2e-5 - mean(e)) < 1e-6
E = np.linspace(-3, 1.6, 200)
M = [mean(e) for e in E]
assert all(x < y for x, y in zip(M, M[1:])) and 1 < M[0] < 1.03

ALT = ("(a) An increasing convex curve. It is almost a line of slope 1 at the left, and a dashed tangent of slope 2.5 touches it at "
       "0.8027. (b) An increasing curve that comes from the height 1 at the left and rises faster and faster. Dashed lines lead "
       "from the height 2.5 to the curve and down to 0.8027.")


@figure("p7-smod-mean-map", size=(0.9 * FULL, 1.95), panels=2, share=False, aspect="auto", alt=ALT)
def mean_map(a, b):
    a.axes(-3, 1.6, -3, 4.8, xlabel="\\eta", ylabel="", xticks=[-2, -1, 1], yticks=[-2, 2, 4], zero="", over=0.2)
    a.curve([(float(e), A(e)) for e in E], color="accent", width=1.3)
    t0, t1 = ROOT - 1.5, ROOT + 0.75
    a.segment((t0, A(ROOT) - 2.5 * 1.5), (t1, A(ROOT) + 2.5 * 0.75), color="ink", width=0.8, dash="dashed")
    a.point((ROOT, A(ROOT)), color="ink")
    a.label((1.0, 4.3), "A", pos="left", color="accent")
    a.caption = "log-normalizer"
    b.axes(-3, 1.6, 0, 5, xlabel="\\eta", ylabel="", xticks=[-2, -1, ROOT], xticklabels=["-2", "-1", "0.8027"],
           yticks=[1, 2.5, 4], yticklabels=["1", "2.5", "4"], zero="", over=0.15)
    b.segment((-3, 1), (-0.45, 1), color="muted", width=0.5)
    b.segment((0, 1), (1.6, 1), color="muted", width=0.5)
    b.curve([(e, m) for e, m in zip(map(float, E), M)], color="accent", width=1.3)
    b.segment((0, 2.5), (ROOT, 2.5), color="ink", width=0.8, dash="dashed")
    b.segment((ROOT, 2.5), (ROOT, 0), color="ink", width=0.8, dash="dashed")
    b.point((ROOT, 2.5), color="ink")
    b.label((1.38, 4.3), "A'", pos="left", color="accent")
    b.caption = "mean map"
