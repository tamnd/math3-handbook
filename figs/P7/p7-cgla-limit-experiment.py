"""P7, Chapter 10, fig:cgla-limit-experiment. The laws of sqrt n (S/n - 1/2) for the number S of heads in n = 10 and n = 100 tosses with
the chance 1/2 + h/sqrt n, h = 0 and h = 1, as steps whose area is 1, and the limit laws N(0, 1/4) and N(1, 1/4).
"""

from math import comb, sqrt
from statistics import NormalDist

from mhb.figlib import FULL, figure

LOW, HIGH = -2.0, 3.0


def steps(n, h):
    """The outline of the chances of sqrt n (S/n - 1/2), divided by the distance 1/sqrt n of the points."""
    p, w = 0.5 + h / sqrt(n), 1 / sqrt(n)
    out, area = [], 0.0
    for k in range(n + 1):
        x, y = sqrt(n) * (k / n - 0.5), comb(n, k) * p ** k * (1 - p) ** (n - k) / w
        area += y * w
        if LOW + w < x < HIGH - w and y > 2e-3:
            out += [(x - w / 2, y), (x + w / 2, y)]
    assert abs(area - 1) < 1e-9
    return [(out[0][0], 0)] + out + [(out[-1][0], 0)]


TOP = 1.02
assert all(max(y for _, y in steps(n, h)) < TOP for n in (10, 100) for h in (0, 1))
assert abs(NormalDist(0, 0.5).pdf(0) - 0.798) < 5e-4

ALT = ("Three panels, each with a solid and a dashed outline. (a) Two coarse staircases with their tops near 0 and 1. (b) Two fine "
       "staircases with nearly the same shape and the centers 0 and 1. (c) Two smooth bell curves of the same width with the centers "
       "0 and 1.")


@figure("p7-cgla-limit-experiment", size=(FULL, 1.8), panels=3, share=False, aspect="auto", alt=ALT)
def limit_experiment(a, b, c):
    for p in (a, b, c):
        p.axes(LOW, HIGH, 0, TOP, xlabel="x", ylabel="", xticks=[-1, 0, 1, 2], yticks=(), over=0.08, zero="")
    for p, n in ((a, 10), (b, 100)):
        p.curve(steps(n, 0), width=0.9)
        p.curve(steps(n, 1), color="ink", dash="dashed", width=0.8)
    xs = [LOW + 0.05 * i for i in range(101)]
    c.curve([(x, NormalDist(0, 0.5).pdf(x)) for x in xs])
    c.curve([(x, NormalDist(1, 0.5).pdf(x)) for x in xs], color="ink", dash="dashed", width=0.9)
