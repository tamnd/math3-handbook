"""C1, Chapter 5, fig:tgi-opening. A periodic function, its samples and the trigonometric interpolant.

f(x) = exp(sin 2x) on [0, 2 pi], sampled at N = 8 and N = 16 equispaced points x_j = 2 pi j/N. The interpolant is
computed from the FFT of the samples (Section 5.1). The program checks that the interpolant takes the sampled
values and that its largest error on a fine grid is 0.0785 for N = 8 and 0.00107 for N = 16.
"""

import math

import numpy as np

from _tgi import interp
from mhb.figlib import FULL, figure, style


def f(x):
    return np.exp(np.sin(2 * np.asarray(x, float)))


X = np.linspace(0, 2 * math.pi, 1201)
RUNS = {}
for n in (8, 16):
    xs = 2 * math.pi * np.arange(n) / n
    p = interp(f(xs), X)
    assert np.allclose(interp(f(xs), xs), f(xs), atol=1e-13)
    RUNS[n] = (xs, p, float(np.abs(p - f(X)).max()))
assert abs(RUNS[8][2] - 0.0785) < 5e-4 and abs(RUNS[16][2] - 0.00107) < 1e-5

ALT = ("Two plots side by side over x from 0 to 2 pi of the function exp(sin 2x), which has two humps reaching e and "
       "two dips to 1/e. (a) Eight sample dots and the interpolant in the accent colour, which follows the function "
       "closely but misses it by up to 0.08 on the slopes between the dots. (b) Sixteen sample dots; the interpolant "
       "and the function cannot be told apart.")


@figure("c1-tgi-opening", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    for ax, n in ((a, 8), (b, 16)):
        xs, p, err = RUNS[n]
        ax.axes(0, 2 * math.pi, 0, 3, xlabel="x", ylabel="", xticks=[0, math.pi, 2 * math.pi], yticks=[1, 2],
                xticklabels=["0", r"\pi", r"2\pi"], origin=(0, 0), zero="", over=0.3, grid=True)
        ax.curve([(float(x), float(y)) for x, y in zip(X, f(X))], color="ink", width=style.CURVE)
        ax.curve([(float(x), float(y)) for x, y in zip(X, p)], color="accent", width=style.VECTOR, dash="dashed")
        for x in xs:
            ax.point((float(x), float(f(x))), r=1.5)
        ax.caption = f"N = {n}, largest error {err:.2g}"
