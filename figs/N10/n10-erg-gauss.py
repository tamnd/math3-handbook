"""N10, Chapter 11, fig:erg-gauss. The Gauss map and its invariant density.

The Gauss map is G(x) = 1/x - floor(1/x) on (0, 1), with G(0) = 0. The left panel draws its branches 1/x - k on
(1/(k + 1), 1/k] for k = 1, ..., 12. The right panel draws the histogram of 10^6 points of an orbit of
x = pi - 3 in 40 bins, scaled to area 1, under the density 1/((1 + x) log 2). The orbit is computed in floating
point; it is restarted at the next of the points frac(k sqrt 2) whenever it falls on 0. The program checks that
G keeps the integral of the density: for each of 20 intervals [a, b], the mass log2((1 + b)/(1 + a)) equals the
sum over k <= 10^5 of the masses of the preimages [1/(k + b), 1/(k + a)], up to the tail, which is below 10^-5; that
every bar is within 3 percent of the mass of its bin divided by the width; and that the frequency of the first
digit 1 in the continued fraction digits floor(1/x) along the orbit is within 0.003 of log2(4/3) = 0.4150.
"""

import math

from mhb.figlib import FULL, figure, style

from ergkit import density_histogram
from n10tick import halo_ticks

LOG2 = math.log(2)


def rho(x):
    return 1 / ((1 + x) * LOG2)


def mass(a, b):
    return math.log((1 + b) / (1 + a)) / LOG2


for j in range(20):
    a, b = j / 20, (j + 1) / 20
    pre = math.fsum(mass(1 / (k + b), 1 / (k + a)) for k in range(1, 100001))
    assert abs(pre - mass(a, b)) < 1e-5
N, BINS = 1000000, 40
ORBIT, DIGITS = [], []
x, r = math.pi - 3, 0
while len(ORBIT) < N:
    if x == 0:
        r += 1
        x = (r * math.sqrt(2)) % 1
    ORBIT.append(x)
    DIGITS.append(int(1 / x))
    x = (1 / x) % 1
BARS = density_histogram(ORBIT, BINS)
assert all(abs(h / (mass(a, b) * BINS) - 1) < 0.03 for a, b, h in BARS)
assert abs(DIGITS.count(1) / N - math.log2(4 / 3)) < 0.003 and abs(math.log2(4 / 3) - 0.4150) < 5e-5
SY = 0.5

ALT = ("Two panels. Left: the graph of the Gauss map on the unit square, a sequence of decreasing branches, each "
       "falling from height 1 to 0, ever narrower towards x = 0. Right: a histogram of forty bars that falls from "
       "about 1.44 at x = 0 to about 0.72 at x = 1, with the curve of the density in the accent on their tops.")


@figure("n10-erg-gauss", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def gauss(a, b):
    a.view(-0.12, 1.12, -0.12, 1.12)
    a.axes(0, 1, 0, 1, xlabel="x", ylabel="", xticks=[1 / 3, 1 / 2, 1], xticklabels=["1/3", "1/2", "1"],
           yticks=[1], over=0.06)
    for k in range(1, 13):
        lo, hi = 1 / (k + 1), 1 / k
        a.curve([(t, 1 / t - k) for t in (lo + (hi - lo) * i / 60 for i in range(61))], color="ink",
                width=style.VECTOR)
    a.caption = "the map $G$"
    b.view(-0.12, 1.12, -0.1, SY * 1.6 + 0.06)
    for lo, hi, h in BARS:
        b.path([(lo, 0), (hi, 0), (hi, SY * h), (lo, SY * h)], color="muted", closed=True, width=style.CTRL,
               fill="light")
    b.curve([(t / 200, SY * rho(t / 200)) for t in range(201)], color="accent", width=style.CURVE)
    b.axes(0, 1, 0, SY * 1.5, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[SY * 0.5, SY, SY * 1.5],
           yticklabels=["0.5", "1", "1.5"], over=0.06)
    b.caption = "an orbit and the density"
    halo_ticks(a, b)
