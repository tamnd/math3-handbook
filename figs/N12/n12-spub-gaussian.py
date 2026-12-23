"""N12, Chapter 4, fig:spub-gaussian. The spectral measure of exp(-pi x^2) for -d^2/dx^2.

The measure has the density exp(-lambda/(2 pi)) / (2 pi sqrt(lambda)) on (0, infinity) and the distribution function
erf(sqrt(lambda/(2 pi))) / sqrt 2, which rises to 1/sqrt 2. The program samples u at 512 points of [-20, 20),
computes the atoms lambda_k = 4 pi^2 (k/L)^2 and weights |h c_k|^2 / L of the discrete measure (h the grid step, c_k
the FFT), and draws a histogram whose bins run between the midpoints lambda_{k + 1/2} for k = 4, 6, 8, ..., 20, so that
the first bin holds the atoms with |k| <= 4 and each later bin two atoms with k > 0 and their mirror images.
(a) The density and the histogram on [0, 10].
(b) The distribution function. The program checks the total mass, the mass of each bin against the exact measure,
and the histogram against the mean of the density over each bin.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

L, N = 40.0, 512
H = L / N
X = -L / 2 + H * np.arange(N)
C = np.fft.fft(np.exp(-math.pi * X * X))
K = np.fft.fftfreq(N, d=1 / N).astype(int)
W = np.abs(H * C) ** 2 / L
LAMK = 4 * math.pi ** 2 * (K / L) ** 2


def lam_at(k):
    return 4 * math.pi ** 2 * (k / L) ** 2


def cdf(lam):
    return math.erf(math.sqrt(lam / (2 * math.pi))) / math.sqrt(2)


def density(lam):
    return np.exp(-lam / (2 * math.pi)) / (2 * math.pi * np.sqrt(lam))


assert abs(W.sum() - 1 / math.sqrt(2)) < 1e-12
EDGES = [0.0] + [lam_at(k + 0.5) for k in range(4, 22, 2)]
BARS = []
for lo, hi in zip(EDGES, EDGES[1:]):
    mass = float(W[(LAMK >= lo) & (LAMK < hi)].sum())
    assert abs(mass - (cdf(hi) - cdf(lo))) < 2e-3, (lo, mass)
    BARS.append((lo, hi, mass / (hi - lo)))
assert abs(BARS[3][2] - (cdf(EDGES[4]) - cdf(EDGES[3])) / (EDGES[4] - EDGES[3])) < 1e-3
YMAX = 0.5
XMAX = 10.0
assert EDGES[-1] > XMAX > EDGES[-2]
assert max(b[2] for b in BARS) < YMAX

ALT = ("Two panels. Left: a curve that falls steeply from a spike at 0 and then decays slowly towards 0 by 10, with "
       "a histogram of nine bars, the first narrow and the others wider to the right, whose tops follow the curve closely. Right: an increasing "
       "curve that rises quickly from 0 and levels off at 1 over root 2, about 0.71, marked by a dashed line.")


@figure("n12-spub-gaussian", size=(FULL, 1.9), panels=2, aspect="auto", share=False, alt=ALT)
def gaussian(a, b):
    a.axes(0, XMAX, 0, YMAX, xlabel=r"\lambda", ylabel="", xticks=[2, 4, 6, 8, 10], yticks=[0.1, 0.2, 0.3, 0.4])
    for lo, hi, y in BARS:
        hi = min(hi, XMAX)
        a.region([(lo, 0), (hi, 0), (hi, y), (lo, y)], color="accent", k=0.75, edge="muted", width=0.4)
    a.function(density, 0.1, XMAX, n=400, ymax=YMAX, color="accent")
    b.axes(0, 40, 0, 0.8, xlabel=r"\lambda", ylabel="", xticks=[10, 20, 30, 40], yticks=[0.2, 0.4, 0.6])
    b.path([(0, 1 / math.sqrt(2)), (40, 1 / math.sqrt(2))], color="muted", width=0.5, dash="dashed")
    b.function(cdf, 0, 40, n=400, color="accent")
    b.label((40, 1 / math.sqrt(2)), r"1/\sqrt 2", pos="below left", size="footnotesize")
    a.caption = "density and histogram"
    b.caption = r"$\mu_u([0, \lambda])$"
