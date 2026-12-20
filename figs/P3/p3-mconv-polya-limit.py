"""P3, Chapter 11, fig:mconv-polya-limit. The limits of Pólya's urn against the beta laws.

numpy seed 2 runs 10^4 urns for 1000 draws, all at once, from one red and two blue balls (panel a) and from two red
and three blue balls (panel b). Each panel is a histogram of M_1000 with 20 bins, scaled as a density, against the
beta density of prop:mconv-polya: 2(1 - x) for r = 1, b = 2, and 12 x (1 - x)^2 for r = 2, b = 3. The uniform case
r = b = 1 is in fig:mconv-opening. The program prints the Kolmogorov distance of each sample to its beta law and
checks that it is below 0.02.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(2)
RUNS, DRAWS, BINS = 10_000, 1000, 20


def limits(r, b):
    red = np.full(RUNS, r)
    for n in range(DRAWS):
        red += rng.random(RUNS) * (r + b + n) < red
    return red / (r + b + DRAWS)


def ks(m, cdf):
    m = np.sort(m)
    k = np.arange(1, RUNS + 1) / RUNS
    return max(np.abs(k - cdf(m)).max(), np.abs(k - 1 / RUNS - cdf(m)).max())


M12, M23 = limits(1, 2), limits(2, 3)
D12 = ks(M12, lambda x: 1 - (1 - x) ** 2)
D23 = ks(M23, lambda x: 6 * x**2 - 8 * x**3 + 3 * x**4)
print(f"Kolmogorov distance: r=1 b=2 {D12:.4f}, r=2 b=3 {D23:.4f}")
assert D12 < 0.02 and D23 < 0.02
H12 = np.histogram(M12, bins=BINS, range=(0, 1))[0] * BINS / RUNS
H23 = np.histogram(M23, bins=BINS, range=(0, 1))[0] * BINS / RUNS
TOP = 2.2

ALT = ("Two histograms over the interval from 0 to 1. (a) The bars fall from about 2 at the left to near 0 at the "
       "right, along a straight falling line. (b) The bars rise to a peak near one third and fall to 0 at 1, along a "
       "smooth hump.")


def panel(a, h, dens, cap):
    a.axes(0, 1, 0, TOP, xlabel="x", ylabel="", xticks=[0, 0.5, 1], yticks=[1, 2], over=0.03, zero="")
    for i, v in enumerate(h):
        x0, x1 = i / BINS, (i + 1) / BINS
        a.region([(x0, 0), (x1, 0), (x1, v), (x0, v)], color="series1", edge="series1", width=0.3)
    a.curve([(i / 100, dens(i / 100)) for i in range(101)], color="series2", width=1.1)
    a.caption = cap


@figure("p3-mconv-polya-limit", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def polya_limit(a, b):
    panel(a, H12, lambda x: 2 * (1 - x), r"one red and two blue balls")
    panel(b, H23, lambda x: 12 * x * (1 - x) ** 2, r"two red and three blue balls")
