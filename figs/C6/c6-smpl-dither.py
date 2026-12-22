"""C6, Chapter 2, fig:smpl-dither. The spectrum of a quiet tone after rounding, without and with dither.

The tone is 0.75 sin(2 pi 0.051 n) with the rounding step 1 and 1000 samples. With dither, a uniform number of
[-1/2, 1/2) is added before the rounding and subtracted after it, and the squared sizes are averaged over 200 runs
(seed 1). Levels are in dB against the tone. The program checks the harmonics without dither and the flat floor
10 log10((1/12/1000)/(0.75/2)^2) = -32.3 dB with it.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N, K, A = 1000, 51, 0.75
x = A * np.sin(2 * np.pi * K * np.arange(N) / N)


def power(y):
    return np.abs(np.fft.rfft(y) / N) ** 2


ref = (A / 2) ** 2
plain = 10 * np.log10(power(np.floor(x + 0.5)) / ref + 1e-30)
rng = np.random.default_rng(1)
runs = 200
acc = np.zeros(N // 2 + 1)
for _ in range(runs):
    d = rng.random(N) - 0.5
    acc += power(np.floor(x + d + 0.5) - d) / runs
dith = 10 * np.log10(acc / ref)
floor = 10 * math.log10(1 / 12 / N / ref)
others = [k for k in range(1, N // 2) if k != K]
assert round(floor, 1) == -32.3
assert abs(dith[K]) < 0.3
assert max(abs(dith[k] - floor) for k in others) < 1.5
assert plain[3 * K] > -15 and max(plain[k] for k in others) == plain[3 * K]
third = float(plain[3 * K])

ALT = ("Two panels with the frequency from 0 to F/2 across and levels from -50 to 0 decibels up. Left, without dither: "
       "the line of the tone and many lines at other frequencies, the highest near -10 decibels. Right, with "
       "dither: the line of the tone over a flat floor near -32 decibels.")
LOW = -50.0


@figure("c6-smpl-dither", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def dither(left, right):
    assert -10.5 < third < -9.5, third
    for c, lev, cap in ((left, plain, "without dither"), (right, dith, "with dither")):
        c.axes(0, 0.5, LOW, 2, xlabel=r"\nu/F", ylabel=r"\mathrm{dB}", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5],
               yticks=[-40, -20, 0], over=0.02, zero="", origin=(0.0, LOW))
        c.caption = cap
        for k in range(1, N // 2):
            if c is left and lev[k] > LOW:
                c.segment((k / N, LOW), (k / N, float(lev[k])), color="accent" if k == K else "ink",
                          width=1.3 if k == K else 0.6)
    pts = [(k / N, float(dith[k])) for k in range(1, N // 2) if k != K]
    right.polygon([(1 / N, LOW)] + pts + [(0.499, LOW)], fill="light", color=None)
    right.polyline(pts, color="ink", width=0.4)
    right.segment((K / N, LOW), (K / N, float(dith[K])), color="accent", width=1.3)
