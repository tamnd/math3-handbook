"""P4, Chapter 12, fig:ctm-annulus. Planar paths in an annulus, and the probability to come close to 0 again.

Panel a: three paths from (1, 0) up to the exit from 1/2 < |y| < 2, mesh 1/1000, seed 12. Panel b: the probability to
reach the distance 1/2 before R, from the distance 1. The program checks the number of the paths that end inside, the
value 1/2 for R = 2 and d = 2, and the limits.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

H = 1 / 1000
rng = np.random.default_rng(12)
PATHS = []
for _ in range(3):
    p = np.vstack([[1.0, 0.0], [1.0, 0.0] + np.cumsum(math.sqrt(H) * rng.standard_normal((20000, 2)), axis=0)])
    r = np.hypot(*p.T)
    out = (r <= 0.5) | (r >= 2)
    assert out.any()
    PATHS.append(p[:int(np.argmax(out)) + 1])
INSIDE = [i for i, p in enumerate(PATHS) if float(np.hypot(*p[-1])) <= 0.5]
assert INSIDE == [1]


def prob(d, R):
    h = (lambda x: x) if d == 1 else math.log if d == 2 else (lambda x: 1 / x)
    return (h(R) - h(1)) / (h(R) - h(0.5))


assert abs(prob(2, 2) - 0.5) < 1e-12 and abs(prob(3, 1e9) - 0.5) < 1e-8 and prob(1, 1e4) > 0.9999
assert abs(prob(2, 1e4) - 0.93) < 1e-2

ALT = ("Two panels. Panel a has two circles with one centre, the outer one four times as large as the inner one, and a "
       "dot halfway between the centre and the outer circle, on the right. Three ragged paths start at the dot. One "
       "ends on the inner circle, one at the top and one at the bottom of the outer circle. Panel b has three curves "
       "that rise from 0 at the distance 1, on a logarithmic scale up to 10000. The highest one comes quickly to 1, "
       "the middle one rises slowly to about 0.93, and the lowest one stays below a dashed line at one half.")


@figure("p4-ctm-annulus", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def annulus(a, b):
    a.view(-2.25, 2.25, -2.25, 2.25)
    for r in (0.5, 2):
        a.circle((0, 0), r, color="ink", width=0.8)
    for p, col in zip(PATHS, ("series1", "series2", "series3")):
        a.path([(round(float(x), 3), round(float(y), 3)) for x, y in p[::3]] + [tuple(float(v) for v in p[-1])],
               color=col, width=0.4)
        a.point(tuple(float(v) for v in p[-1]), color=col, r=1.7)
    a.point((0, 0), color="ink", r=1.1)
    a.point((1, 0), color="ink", r=2.0)
    s = 4.0
    b.axes(0, 4, 0, s, xlabel="R", ylabel="", xticks=[1, 2, 3, 4], xticklabels=["10", "10^2", "10^3", "10^4"],
           yticks=[s / 2, s], yticklabels=["0.5", "1"], over=0.3, zero="1")
    b.path([(0, s / 2), (4, s / 2)], color="muted", width=0.5, dash="dashed")
    for d, col, dash in ((1, "series1", "solid"), (2, "series2", "dashed"), (3, "series3", "dotted")):
        b.curve([(k / 25, s * prob(d, 10 ** (k / 25))) for k in range(101)], color=col, width=1.1, dash=dash)
    b.label((0.75, s * prob(1, 10 ** 0.75)), "d = 1", pos="above left", size="footnotesize", color="series1", halo=True)
    b.label((2.2, s * prob(2, 10 ** 2.2)), "d = 2", pos="below right", size="footnotesize", color="series2", halo=True)
    b.label((2.2, s * prob(3, 10 ** 2.2)), "d = 3", pos="below", size="footnotesize", color="series3", halo=True)
