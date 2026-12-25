"""C6, Chapter 2, fig:smpl-hold. Holding and joining the samples, and the factors on the spectrum.

The factors are |sinc(v)| and sinc(v)^2 with v = xi/F. The program checks them against numerical transforms of the box
on [0, 1] and of the triangle on [-1, 1], and checks the loss of 3.9224 dB of the hold at v = 1/2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def f(t):
    return 1.6 + 0.9 * math.sin(0.9 * t) + 0.4 * math.sin(2.1 * t + 1)


s = (np.arange(20000) + 0.5) / 20000
for v in (0.2, 0.5, 1.3, 1.8):
    wave = np.exp(-2j * np.pi * v * s)
    assert abs(abs(np.mean(wave)) - abs(np.sinc(v))) < 1e-7
    assert abs(2 * np.mean((1 - s) * np.cos(2 * np.pi * v * s)) - np.sinc(v) ** 2) < 1e-7
LOSS = 20 * math.log10(np.sinc(0.5))
assert round(LOSS, 4) == -3.9224

ALT = ("Two panels. Left: a smooth thin curve with eight marked samples, the stairs that keep each sample until the "
       "next one, and the dashed lines that join the samples. Right: two curves that start at 1 and fall to 0 at "
       "the rate F. The curve of the hold is above the curve of the lines, and its value 0.64 at F/2 is marked.")


@figure("c6-smpl-hold", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def hold(left, right):
    left.axes(0, 7.6, 0, 2.9, xlabel="n", ylabel="", xticks=range(8), yticks=(), over=0.2, zero="")
    left.function(f, 0, 7.6, n=200, color="muted", width=0.6)
    stairs = []
    for n in range(8):
        stairs += [(n, f(n)), (min(n + 1, 7.6), f(n))]
    left.polyline(stairs, color="series1", width=1.0)
    left.polyline([(n, f(n)) for n in range(8)], color="series2", width=1.0, dash="dashed")
    for n in range(8):
        left.point((n, f(n)), r=1.6)
    left.caption = "between the samples"
    right.axes(0, 2, 0, 1, xlabel=r"\xi", ylabel="", xticks=[0, 0.5, 1, 2], xticklabels=["0", r"\frac F2", "F", "2F"],
               yticks=[0.64, 1], yticklabels=["0.64", "1"], over=0.08, zero="")
    right.helper((0.5, 0), (0.5, 2 / math.pi))
    right.helper((0, 2 / math.pi), (0.5, 2 / math.pi))
    right.function(lambda v: abs(float(np.sinc(v))), 0, 2, n=300, color="series1", width=1.1)
    right.function(lambda v: float(np.sinc(v)) ** 2, 0, 2, n=300, color="series2", width=1.0, dash="dashed")
    right.point((0.5, 2 / math.pi), r=1.8)
    right.caption = "the factors on the spectrum"
