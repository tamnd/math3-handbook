"""C1, Chapter 5, fig:tgi-convolution. A signal, a kernel, and their circular and linear convolutions.

The signal a has length 16 with a_j = 1 for j = 10, ..., 15 and 0 otherwise; the kernel b = (1, 1, 1, 1)/4 is a
moving average. The program computes the circular convolution of length 16 by the FFT (b padded with zeros to 16)
and the linear convolution of length 19 by zero padding to 32, checks both against the direct sums, and checks that
the circular one wraps the tail of the linear one around: c_j = l_j + l_{j+16}.
"""

import numpy as np

from _tgi import fft, ifft
from mhb.figlib import FULL, figure, style

A = np.zeros(16)
A[10:] = 1
B = np.full(4, 0.25)
BP = np.concatenate([B, np.zeros(12)])
CIRC = ifft(fft(A) * fft(BP)).real
LIN = ifft(fft(np.concatenate([A, np.zeros(16)])) * fft(np.concatenate([B, np.zeros(28)]))).real[:19]
assert np.allclose(CIRC, [sum(A[i] * BP[(j - i) % 16] for i in range(16)) for j in range(16)], atol=1e-14)
assert np.allclose(LIN, np.convolve(A, B), atol=1e-14)
assert np.allclose(CIRC, LIN[:16] + np.concatenate([LIN[16:], np.zeros(13)]), atol=1e-14)

ALT = ("Three stem plots against the index j. (a) The signal: zeros up to j = 9 and ones from j = 10 to 15, with "
       "the kernel of four values 1/4 in the accent colour at j = 0 to 3. (b) The circular convolution of length "
       "16: a ramp up from j = 10 to 13 at height 1, and at j = 0, 1, 2 the values 3/4, 1/2, 1/4 that wrapped "
       "around from the end. (c) The linear convolution of length 19: the same ramp, and the tail 3/4, 1/2, 1/4 "
       "at j = 16, 17, 18 where it belongs.")


def stems(ax, vals, color="ink", start=0):
    for j, v in enumerate(vals):
        if abs(v) > 1e-12:
            ax.segment((start + j, 0), (start + j, float(v)), color=color, width=style.VECTOR)
        ax.point((start + j, float(v)), r=1.3, color=color, hollow=abs(v) < 1e-12)


@figure("c1-tgi-convolution", size=(FULL, 1.8), panels=3, share=False, aspect="auto", alt=ALT)
def convolution(a, b, c):
    for ax, cap in ((a, "signal and kernel"), (b, "circular"), (c, "linear")):
        ax.axes(-0.5, 19.5, 0, 1.15, xlabel="j", ylabel="", xticks=[0, 8, 16], yticks=[0.5, 1], origin=(-0.5, 0),
                zero="", over=0.5, grid=True)
        ax.caption = cap
    stems(a, A)
    stems(a, B, color="accent")
    stems(b, CIRC)
    stems(c, LIN)
