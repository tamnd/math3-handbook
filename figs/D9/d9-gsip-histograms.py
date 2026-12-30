"""D9, Chapter 9, fig:gsip-histograms. Panel (a): the law of f = (x_1 x_2 + x_2 x_3 + ... + x_n x_1)/sqrt(n) for
n = 200, with uniform signs (bars) and with independent standard Gaussian variables (curve). Panel (b): the law of
x_1 x_2, with signs (two atoms of mass 1/2 at -1 and 1) and with Gaussian variables (the density K_0(|u|)/pi).

All values are exact or come from quadrature. With signs, the products y_i = x_i x_{i+1} are uniform on the sign
vectors with product 1, so f = (n - 2m)/sqrt(n) with m even and probability C(n, m)/2^(n-1). A bar has the width
4/sqrt(n) of the step between two values and the height of its probability over the width. With Gaussian
variables f = g^T M g, where M has the eigenvalues cos(2 pi j/n)/sqrt(n); the density comes from the inversion
formula for the characteristic function prod_j (1 - 2 i lambda_j t)^(-1/2). The density of g_1 g_2 is K_0(|u|)/pi
with K_0(u) = int_0^infinity exp(-u cosh s) ds. The program checks the masses, the variances, the fourth moments
3 - 2/n and 3 + 18/n, and that the bars and the curve differ by little at the points of the bars.
"""

import math

import numpy as np

from mhb.figlib import figure, style

N = 200
W = 4 / math.sqrt(N)

VALS, PROBS = [], []
for m in range(0, N + 1, 2):
    VALS.append((N - 2 * m) / math.sqrt(N))
    PROBS.append(math.comb(N, m) / 2 ** (N - 1))
assert abs(sum(PROBS) - 1) < 1e-12
assert abs(sum(p * v * v for v, p in zip(VALS, PROBS)) - 1) < 1e-12
assert abs(sum(p * v ** 4 for v, p in zip(VALS, PROBS)) - (3 - 2 / N)) < 1e-10

LAM = np.cos(2 * np.pi * np.arange(N) / N) / math.sqrt(N)
T = np.linspace(0, 40, 40001)
CHF = np.prod(1 / np.sqrt(1 - 2j * np.outer(T, LAM)), axis=1)
assert abs(CHF[-1]) < 1e-30


def gauss_density(u):
    y = np.real(np.exp(-1j * T * u) * CHF)
    return float(np.trapezoid(y, T)) / math.pi


UU = np.linspace(-4.4, 4.4, 221)
DENS = [gauss_density(u) for u in UU]
mass = float(np.trapezoid(DENS, UU))
var = float(np.trapezoid(np.array(DENS) * UU ** 2, UU))
m4 = float(np.trapezoid(np.array(DENS) * UU ** 4, UU))
assert abs(mass - 1) < 2e-4 and abs(var - 1) < 3e-3 and abs(m4 - (3 + 18 / N)) < 0.03
assert abs(gauss_density(0) - 0.40348) < 1e-4
gap = max(abs(p / W - gauss_density(v)) for v, p in zip(VALS, PROBS) if abs(v) < 4)
assert gap < 0.02

S = np.linspace(0, 12, 24001)


def k0(u):
    return float(np.trapezoid(np.exp(-u * np.cosh(S)), S))


UP = np.linspace(0.03, 3.6, 120)
K = [k0(u) / math.pi for u in UP]
# the mass of the density of g_1 g_2: 2 int_0^infinity K_0/pi = 1 (the part below 0.03 by K_0(u) ~ -ln(u/2) - 0.5772)
head = 2 * 0.03 * (-math.log(0.015) + 1 - 0.5772) / math.pi
tail = 2 * float(np.trapezoid(K, UP)) + 2 * float(np.trapezoid([k0(u) / math.pi for u in np.linspace(3.6, 30, 600)],
                                                               np.linspace(3.6, 30, 600)))
assert abs(head + tail - 1) < 2e-3
YMAX = 1.0
assert K[0] > YMAX and min(abs(u - 1) for u in UP) < 0.02

ALT = ("Two panels. Left: a histogram of narrow bars from -4 to 4, shaped like a bell with height about 0.4 at 0, "
       "and a smooth curve that runs along the tops of the bars. Right: two thin vertical bars of height one half "
       "at -1 and 1, and a curve symmetric about 0 that is high near 0 and falls fast on both sides.")


@figure("d9-gsip-histograms", size=(5.3, 2.4), panels=2, aspect="auto", alt=ALT)
def draw(a, b):
    a.axes(-4.4, 4.4, 0, 0.5, xlabel="u", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.2, 0.4], over=0.2,
           origin=(-4.4, 0), zero="")
    for v, p in zip(VALS, PROBS):
        if abs(v) <= 4.3:
            box = [(v - W / 2, 0), (v + W / 2, 0), (v + W / 2, p / W), (v - W / 2, p / W)]
            a.region(box, color="series1", k=0.45)
            a.polygon(box, color="ink", width=style.CTRL)
    a.curve(list(zip(UU, DENS)), color="series2", width=style.CURVE)
    a.label((2.6, 0.42), r"n = 200", pos="right", size="footnotesize")
    b.axes(-3.6, 3.6, 0, YMAX, xlabel="u", ylabel="", xticks=[-3, -1, 0, 1, 3], yticks=[0.5, 1], over=0.2,
           origin=(-3.6, 0), zero="")
    for s in (-1, 1):
        b.segment((s, 0), (s, 0.5), color="series1", width=2.2)
        b.point((s, 0.5), color="series1", r=2.0)
    pts = [(u, k) for u, k in zip(UP, K) if k <= YMAX]
    b.curve(pts, color="series2", width=style.CURVE)
    b.curve([(-u, k) for u, k in pts], color="series2", width=style.CURVE)
    b.label((1.5, 0.85), r"x_1 x_2", pos="right", size="footnotesize")
