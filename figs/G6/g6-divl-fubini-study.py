"""G6, Chapter 5, fig:divl-fubini-study. The curvature of O(1): the density and its integral over a disc.

(a) The function 1/(pi (1 + r^2)^2) for z = r real, -3 <= r <= 3. (b) The integral R^2/(1 + R^2) of the density over
the disc |z| < R. The program checks the integral numerically, its value 1/2 for R = 1, and the limit 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def density(r):
    return 1 / (math.pi * (1 + r * r) ** 2)


def part(R):
    return R * R / (1 + R * R)


for R in (0.5, 1.0, 3.0):
    n = 20000
    s = sum(density((k + 0.5) * R / n) * 2 * math.pi * (k + 0.5) * R / n for k in range(n)) * R / n
    assert abs(s - part(R)) < 1e-7
assert part(1) == 0.5 and part(1e4) > 0.99999999

ALT = ("Two graphs. (a) A bell curve over the real axis from minus 3 to 3 with the maximum 1 over pi at 0. (b) A curve "
       "that rises from 0 through the marked point (1, 1/2) towards the dashed line at height 1.")


@figure("g6-divl-fubini-study", size=(FULL * 0.95, 1.7), panels=2, share=False, alt=ALT)
def plot(a, b):
    a.axes(-3, 3, 0, 0.36, xlabel="z", ylabel="", xticks=[-2, -1, 1, 2], yticks=[], over=0.25)
    t = np.linspace(-3, 3, 241)
    a.curve([(r, density(r)) for r in t], color="accent")
    a.point((0, 1 / math.pi), r=1.7)
    a.label((0, 1 / math.pi), r"\frac{1}{\pi}", pos="right", size="footnotesize", gap=6)
    a.aspect = "auto"
    b.axes(0, 5, 0, 1.1, xlabel="R", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1], yticklabels=[r"\frac{1}{2}", "1"],
           over=0.25)
    b.segment((0, 1), (5, 1), color="muted", width=0.6, dash="dashed")
    b.segment((1, 0), (1, 0.5), color="muted", width=0.5)
    b.segment((0, 0.5), (1, 0.5), color="muted", width=0.5)
    b.curve([(r, part(r)) for r in np.linspace(0, 5, 241)], color="accent")
    b.point((1, 0.5), r=2.0)
    b.aspect = "auto"
