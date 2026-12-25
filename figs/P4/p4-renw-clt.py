"""P4, Chapter 7, fig:renw-clt. The number of wet days in a winter, for the rain chain and in the record.

The chain on {0, 1} has a = 269/2148 and b = 1/2 (Chapter 1). Panel (a) simulates 20000 winters of 90 days, each from
the stationary law, with numpy seed 4. Panel (b) shows the counts of the winters 1991/92 to 2020/21 at Los Angeles.
The program checks 90 pi_1 = 18.0 and the standard deviation 5.63 of the central limit theorem, the mean 17.9 and
the standard deviation 7.07 of the record, and that 14 winters lie outside the inner band and 3 outside the outer one.
"""

import math

import numpy as np
from _renw import bars

from mhb.figlib import FULL, figure

A, B, DAYS, RUNS = 269 / 2148, 1 / 2, 90, 20000
PI = A / (A + B)
MEAN = DAYS * PI
SD = math.sqrt(DAYS * A * B * (2 - A - B) / (A + B) ** 3)
assert f"{MEAN:.1f}" == "18.0" and f"{SD:.2f}" == "5.63"
rng = np.random.default_rng(4)
x = rng.random(RUNS) < PI
count = x.astype(int)
for _ in range(DAYS - 1):
    r = rng.random(RUNS)
    x = np.where(x, r >= B, r < A)
    count += x
FREQ = np.bincount(count, minlength=DAYS + 1) / RUNS
RECORD = [23, 32, 13, 24, 16, 25, 28, 13, 18, 20, 12, 15, 19, 27, 12, 13, 24, 16, 22, 20, 10, 20, 7, 14, 14, 32, 5, 22,
          12, 8]
assert f"{np.mean(RECORD):.1f}" == "17.9" and f"{np.std(RECORD, ddof=1):.2f}" == "7.07"
assert sum(abs(r - MEAN) > SD for r in RECORD) == 14 and sum(abs(r - MEAN) > 2 * SD for r in RECORD) == 3

ALT = ("Panel a shows a bell-shaped histogram, a little skewed to the right, with the normal density drawn over it. "
       "Panel b shows 30 dots for the winters from 1992 to 2021 between 5 and 32, with a dark band around the line 18 "
       "and a lighter band twice as wide. Fourteen dots lie outside the dark band and three outside both.")


@figure("p4-renw-clt", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def clt(a, b):
    a.axes(-3.5, 4, 0, 0.45, xlabel="z", ylabel="", xticks=[-2, 2], yticks=(), over=0.02, zero="0")
    for k in range(DAYS + 1):
        z = (k - MEAN) / SD
        if -3.4 < z < 4:
            bars(a, z - 0.5 / SD, 1 / SD, [float(FREQ[k] * SD)], "series1", 0.7)
    a.curve([(z / 20, math.exp(-z * z / 800) / math.sqrt(2 * math.pi)) for z in range(-70, 81)], color="ink", width=0.9)
    a.caption = "simulated winters"
    b.axes(1991, 2022, 0, 35, xlabel="", ylabel="", xticks=[2000, 2010, 2020], yticks=[10, 18, 30], over=0.6,
           origin=(1991, 0), zero="")
    for m, k in ((2, 0.88), (1, 0.72)):
        b.region([(1991, MEAN - m * SD), (2022, MEAN - m * SD), (2022, MEAN + m * SD), (1991, MEAN + m * SD)],
                 color="series1", k=k)
    b.path([(1991, MEAN), (2022, MEAN)], color="muted", width=0.6, dash="dashed")
    for i, r in enumerate(RECORD):
        b.point((1992 + i, r), color="ink", r=1.5)
    b.caption = "wet days in the winters of the record"
