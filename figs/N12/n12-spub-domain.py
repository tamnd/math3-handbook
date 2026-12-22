"""N12, Chapter 4, fig:spub-domain. A vector in the domain of A and a vector outside it.

For A = -d^2/dx^2 on the line, unit vectors x and y with spectral densities
mu_x: exp(-lambda/(2 pi)) / (pi sqrt(2 lambda)), the normalized measure of the Gaussian exp(-pi x^2), and
mu_y: (3/2) (1 + lambda)^{-5/2}.
(a) The two densities on [0, 40], on a log10 scale: the density of y decays like a power and overtakes the
density of x near lambda = 32. (b) The partial integrals of lambda^2 against them on [0, 400]. For x the integral
converges to 3 pi^2, so x is in D(A); for y it is 3 sqrt(1 + L) + 6/sqrt(1 + L) - (1 + L)^{-3/2} - 8, which grows like
3 sqrt(L), so y is not in D(A). The program checks the masses, the limit 3 pi^2 and the closed form for y.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def dens_x(lam):
    return np.exp(-lam / (2 * math.pi)) / (math.pi * np.sqrt(2 * lam))


def dens_y(lam):
    return 1.5 * (1 + lam) ** -2.5


def partial_y(cap):
    w = 1 + cap
    return 3 * math.sqrt(w) + 6 / math.sqrt(w) - w ** -1.5 - 8


H = 1e-4                                 # lambda = s^2 removes the singularity of dens_x at 0
S = (np.arange(400000) + 0.5) * H        # midpoints of [0, 40]
mass_x = H * np.sum(2 * S * dens_x(S * S))
assert abs(mass_x - 1) < 1e-8, mass_x
LAM = np.linspace(0, 2000, 2000001)
assert abs(np.trapezoid(dens_y(LAM), LAM) - (1 - 2001 ** -1.5)) < 1e-6
GRID = np.linspace(0, 400, 1001)
FINE = np.linspace(0, 400, 400001)
GX = FINE ** 1.5 * np.exp(-FINE / (2 * math.pi)) / (math.pi * math.sqrt(2))
GY = FINE ** 2 * dens_y(FINE)
cum_x = np.concatenate([[0], np.cumsum(np.diff(FINE) * 0.5 * (GX[1:] + GX[:-1]))])
cum_y = np.concatenate([[0], np.cumsum(np.diff(FINE) * 0.5 * (GY[1:] + GY[:-1]))])
assert abs(cum_x[-1] - 3 * math.pi ** 2) < 1e-6, cum_x[-1]
assert abs(cum_y[-1] - partial_y(400)) < 1e-6, (cum_y[-1], partial_y(400))
PX = np.interp(GRID, FINE, cum_x)
PY = np.array([partial_y(c) for c in GRID])
YMAX = 60.0
assert PX.max() < YMAX and PY.max() < YMAX
assert dens_x(31.0) > dens_y(31.0) and dens_x(33.0) < dens_y(33.0)   # the tails cross near lambda = 32
LOGMIN, LOGMAX = -4.6, 0.6
assert LOGMIN < math.log10(dens_x(40.0)) and math.log10(dens_x(0.02)) < LOGMAX


def log_x(lam):
    return np.log10(dens_x(lam))


def log_y(lam):
    return np.log10(dens_y(lam))


ALT = ("Two panels. Left: two decreasing densities on [0, 40] on a logarithmic scale; the density of x has a "
       "spike at 0 and falls along a nearly straight line, the density of y starts at 1.5 and bends, falling like "
       "a power, and lies above the other beyond lambda = 32. Right: the partial integrals of "
       "lambda squared up to 400. The curve for x levels off at 3 pi^2, about 29.6, marked by a dashed line; the "
       "curve for y keeps rising like a square root.")


@figure("n12-spub-domain", size=(FULL, 1.9), panels=2, aspect="auto", share=False, alt=ALT)
def domain(a, b):
    a.axes(0, 40, LOGMIN, LOGMAX, xlabel=r"\lambda", ylabel="", xticks=[10, 20, 30, 40], yticks=[-4, -2, 0],
           yticklabels=["10^{-4}", "10^{-2}", "1"], origin=(0, LOGMIN), zero="")
    a.function(log_x, 0.02, 40, n=400, color="accent")
    a.function(log_y, 0, 40, n=300, color="ink", width=0.8)
    a.label((12.0, float(log_x(12.0))), "x", pos="above right", size="footnotesize", color="accent")
    a.label((12.0, float(log_y(12.0))), "y", pos="below left", size="footnotesize")
    b.axes(0, 400, 0, YMAX, xlabel=r"\Lambda", ylabel="", xticks=[100, 200, 300, 400], yticks=[20, 40])
    b.path([(0, 3 * math.pi ** 2), (400, 3 * math.pi ** 2)], color="muted", width=0.5, dash="dashed")
    b.curve(list(zip(GRID, PX)), color="accent")
    b.curve(list(zip(GRID, PY)), color="ink", width=0.8)
    b.label((300, 3 * math.pi ** 2), "x", pos="above", size="footnotesize", color="accent")
    b.label((330, partial_y(330)), "y", pos="above left", size="footnotesize")
    a.caption = "the densities"
    b.caption = r"$\int_0^\Lambda \lambda^2 \, d\mu$"
