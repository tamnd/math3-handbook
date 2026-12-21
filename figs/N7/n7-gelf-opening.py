"""N7, Chapter 11, fig:gelf-opening. The function 2 + cos t and the Fourier coefficients of its reciprocal.

Left: 2 + cos t on one period, between 1 and 3. Right: log10 |c_n| for |n| <= 8, where c_n is the n-th Fourier
coefficient of 1/(2 + cos t). With r = 2 - sqrt(3), the coefficients are c_n = (-r)^{|n|} / sqrt(3), so the points
lie on two straight lines that meet at n = 0. The program checks this formula against a discrete Fourier transform
on 256 points, and checks the bounds 1 <= 2 + cos t <= 3.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R = 2 - math.sqrt(3)
NC = 8
C = {n: (-R) ** abs(n) / math.sqrt(3) for n in range(-NC, NC + 1)}

_t = np.arange(256) * 2 * math.pi / 256
_c = np.fft.fft(1 / (2 + np.cos(_t))) / 256
assert all(abs(_c[n % 256] - C[n]) < 1e-12 for n in C)
assert np.min(2 + np.cos(_t)) >= 1 - 1e-12 and np.max(2 + np.cos(_t)) <= 3 + 1e-12
LOG = {n: math.log10(abs(c)) for n, c in C.items()}
assert abs(LOG[0] + 0.2386) < 1e-3 and -4.9 < LOG[NC] < -4.7

ALT = ("Two panels. Left: the graph of 2 + cos t for t from -pi to pi, a wave that starts at 1, rises to 3 at t = 0 "
       "and falls back to 1; it never reaches the t axis. Right: the moduli of the Fourier coefficients of "
       "1/(2 + cos t) for n from -8 to 8 on a logarithmic scale from 1 down to 10^-5. The dots lie on two straight "
       "lines that meet at a peak at n = 0, a tent shape, so the moduli fall by the same factor 2 - sqrt(3), "
       "about 0.27, at each step away from 0.")


@figure("n7-gelf-opening", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def opening(left, right):
    pi = math.pi
    left.axes(-pi, pi, 0, 3.2, xlabel="t", ylabel="", xticks=[-pi, 0, pi],
              xticklabels=[r"-\pi", "0", r"\pi"], yticks=[1, 2, 3], origin=(-pi, 0), over=0.3, zero="")
    left.helper((-pi, 1), (pi, 1))
    left.function(lambda t: 2 + math.cos(t), -pi, pi, color="series1")
    left.caption = r"$2 + \cos t$"
    right.axes(-8.6, 8.6, -5.2, 0, xlabel="n", ylabel=r"|c_n|", xticks=[-8, -4, 0, 4, 8],
               yticks=[0, -1, -2, -3, -4, -5], yticklabels=["1", "10^{-1}", "10^{-2}", "10^{-3}", "10^{-4}",
                                                           "10^{-5}"],
               origin=(-8.6, -5.2), over=0.3, zero="")
    right.path([(-NC, LOG[-NC]), (0, LOG[0]), (NC, LOG[NC])], color="muted", width=0.4, dash="dashed")
    for n in C:
        right.point((n, LOG[n]), r=1.5, color="series2")
    right.caption = r"$|c_n|$ for $1 / (2 + \cos t)$"
