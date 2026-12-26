"""C4, Chapter 6, fig:gdes-linear. Linear convergence for kappa = 10, 100 and 1000.

f(x, y) = (x^2 + kappa y^2)/2 has mu = 1 and L = kappa. Gradient descent with t = 1/L from (1, 1) removes y in the
first step and multiplies x by 1 - 1/kappa in each step, so f(x_k) - f* = (1 - 1/kappa)^{2k}/2 for k >= 1, while
f(x_0) = (1 + kappa)/2. The plot starts at k = 1. In the plot of log10(f(x_k) - f*) against k each run is a straight line with the slope
2 log10(1 - 1/kappa): -0.0915, -0.00873 and -0.000869 per step. The bound (1 - 1/kappa)^k (f(x_0) - f*) of
thm:gdes-strong-rate holds and has half the slope. The program runs the iteration, checks the closed form, the slopes
and the bound, and checks that kappa = 100 reaches 10^{-6} at k = 653 (TestFixedKappa100)."""

import math

from mhb.figlib import WIDE, figure

KAPPAS = (10, 100, 1000)
KMAX, Y0, Y1 = 1000, -8.0, 0.5


def run(kappa, n):
    x, y, out = 1.0, 1.0, []
    for _ in range(n + 1):
        out.append((x * x + kappa * y * y) / 2)
        x, y = x - x / kappa, y - y
    return out


RUNS = {k: run(k, KMAX) for k in KAPPAS}
for kap, fs in RUNS.items():
    assert abs(fs[0] - (1 + kap) / 2) < 1e-12
    for k in (1, 10, 100, KMAX):
        assert abs(fs[k] / ((1 - 1 / kap) ** (2 * k) / 2) - 1) < 1e-9
        assert fs[k] <= (1 - 1 / kap) ** k * fs[0]
assert [round(2 * math.log10(1 - 1 / k), 6) for k in KAPPAS] == [-0.091515, -0.00873, -0.000869]
assert min(k for k, v in enumerate(RUNS[100]) if v < 1e-6) == 653


def pts(fs):
    out = []
    for k, v in enumerate(fs):
        if k == 0:
            continue
        out.append((k, math.log10(v)))
        if math.log10(v) < Y0:
            break
    return out


ALT = ("A plot of values on a logarithmic scale, from 10^-8 to 1, against k from 0 to 1000. Three straight falling "
       "lines start near 1/2 at the left. The line for kappa = 10 falls steeply and leaves the plot before k = 100; "
       "the line for kappa = 100 reaches 10^-8 near k = 900; the line for kappa = 1000 falls slowly and ends near "
       "10^-1.")


@figure("c4-gdes-linear", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def linear(c):
    c.view(-40, 1080, Y0 - 0.9, Y1 + 0.5)
    c.axes(0, KMAX, Y0, Y1, xlabel="k", ylabel="", origin=(0, Y0), zero="",
           xticks=[0, 250, 500, 750, 1000], yticks=[-8, -6, -4, -2, 0],
           yticklabels=["10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"])
    for i, kap in enumerate(KAPPAS):
        c.polyline(pts(RUNS[kap]), color=f"series{i + 1}", width=1.1,
                   dash=("solid", "dashed", "dotted")[i])
    c.label((60, -5.5), r"\kappa = 10", pos="right", color="series1")
    c.label((420, math.log10(RUNS[100][420])), r"\kappa = 100", pos="below left", color="series2")
    c.label((800, math.log10(RUNS[1000][800])), r"\kappa = 1000", pos="above", color="series3")
