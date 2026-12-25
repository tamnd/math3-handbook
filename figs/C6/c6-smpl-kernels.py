"""C6, Chapter 2, fig:smpl-kernels. The kernels sinc(u) and sinc(u) sinc(u/2) for lambda = 2, and their transforms.

In units of the rate, the transforms are the box on [-1/2, 1/2], and the trapezoid that is 1 for |v| <= 1/4 and 0 for
|v| >= 3/4. The program checks both transforms with a numerical integral of the inverse transform.
"""

import numpy as np

from mhb.figlib import FULL, figure


def trapezoid(v):
    return np.clip((0.75 - np.abs(v)) * 2, 0, 1)


v = (np.arange(40000) + 0.5) / 40000 * 2 - 1
for u in (0.0, 0.3, 1.5, 2.7, 5.5):
    wave = np.cos(2 * np.pi * u * v)
    assert abs(np.mean(wave * (np.abs(v) < 0.5)) * 2 - np.sinc(u)) < 1e-4
    assert abs(np.mean(wave * trapezoid(v)) * 2 - np.sinc(u) * np.sinc(u / 2)) < 1e-6
assert abs(np.sinc(5.5)) > 0.05 and abs(np.sinc(5.5) * np.sinc(2.75)) < 0.006

ALT = ("Two panels. Left: the kernel sinc, whose waves are still visible at the ends of the interval from -7 to 7, and "
       "the fast kernel, which is almost flat there. Right: their transforms, a box that ends at -1/2 and 1/2, and a "
       "trapezoid that is 1 up to 1/4 and falls along a line to 0 at 3/4.")


@figure("c6-smpl-kernels", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def kernels(left, right):
    left.axes(-7, 7, -0.25, 1.05, xlabel="u", ylabel="", xticks=[-6, -4, -2, 0, 2, 4, 6], yticks=[0, 1], over=0.1,
              zero="", origin=(-7, -0.25))
    left.construction((-7, 0), (7, 0))
    left.function(lambda u: float(np.sinc(u)), -7, 7, n=500, color="series2", width=0.9, dash="dashed")
    left.function(lambda u: float(np.sinc(u) * np.sinc(u / 2)), -7, 7, n=500, color="series1", width=1.1)
    left.caption = "the kernels"
    right.axes(-1, 1, 0, 1.05, xlabel=r"\xi/F", ylabel="", xticks=[-0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75],
               xticklabels=[r"-\frac34", r"-\frac12", r"-\frac14", "0", r"\frac14", r"\frac12", r"\frac34"],
               yticks=[0, 1], over=0.1, zero="", origin=(-1, 0.0))
    right.polyline([(-0.5, 0), (-0.5, 1), (0.5, 1), (0.5, 0)], color="series2", width=0.9, dash="dashed")
    right.polyline([(-1, 0), (-0.75, 0), (-0.25, 1), (0.25, 1), (0.75, 0), (1, 0)], color="series1", width=1.1)
    right.caption = "their transforms"
