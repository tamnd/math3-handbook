"""P3, Chapter 7, fig:lind-stable. The symmetric stable laws with the characteristic function exp(-|t|^alpha).

The density is f(x) = (1/pi) int_0^infty cos(tx) exp(-t^alpha) dt by the inversion formula of prop:chf-density,
since the characteristic function is real, even and integrable. The tail is
P(X > x) = 1/2 - (1/pi) int_0^infty sin(tx) exp(-t^alpha) / t dt. The program computes both with the trapezoid rule.
Panel (a) draws the densities for alpha = 0.5, 1, 1.5 and 2 on [-4, 4]. Panel (b) draws log10 P(X > x) against
log10 x on [0, 2] for alpha = 1 and 1.5, with the lines log10 C_alpha - alpha log10 x (dashed), where
C_alpha = Gamma(alpha) sin(pi alpha / 2) / pi, and the normal tail for alpha = 2, which leaves the panel. The program
checks f(0) = Gamma(1 + 1/alpha)/pi, the Cauchy and the normal densities, and the Cauchy tail.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

ALPHAS = (0.5, 1.0, 1.5, 2.0)
REACH = {0.5: 2500.0, 1.0: 60.0, 1.5: 40.0, 2.0: 12.0}


def density(alpha, xs, dt=0.002):
    t = np.arange(0, REACH[alpha] + dt / 2, dt)
    w = np.exp(-(t**alpha))
    w[0] *= 0.5
    return [float(np.sum(np.cos(t * x) * w) * dt / math.pi) for x in xs]


def tail(alpha, x, reach=40.0, dt=2e-4):
    t = np.arange(dt, reach, dt)
    return 0.5 - (float(np.sum(np.sin(t * x) * np.exp(-(t**alpha)) / t)) * dt + x * dt / 2) / math.pi


def const(alpha):
    return math.gamma(alpha) * math.sin(math.pi * alpha / 2) / math.pi


XS = np.linspace(-4, 4, 321)
DENS = {a: density(a, XS) for a in ALPHAS}
for a in ALPHAS:
    assert abs(DENS[a][160] - math.gamma(1 + 1 / a) / math.pi) < 1e-5
assert max(abs(f - 1 / (math.pi * (1 + x * x))) for x, f in zip(XS, DENS[1.0])) < 1e-6
assert max(abs(f - math.exp(-x * x / 4) / math.sqrt(4 * math.pi)) for x, f in zip(XS, DENS[2.0])) < 1e-6
LX = np.linspace(0, 2, 41)
TAIL = {a: [math.log10(tail(a, 10**u)) for u in LX] for a in (1.0, 1.5)}
assert max(abs(v - math.log10(0.5 - math.atan(10**u) / math.pi)) for u, v in zip(LX, TAIL[1.0])) < 1e-4
assert abs(TAIL[1.5][-1] - (math.log10(const(1.5)) - 3)) < 0.01
NORMAL = [(float(u), math.log10(0.5 * math.erfc(10**u / 2))) for u in LX if 0.5 * math.erfc(10**u / 2) > 1.2e-4]

ALT = ("Two panels. (a) Four symmetric bell-shaped densities over -4 to 4: the one for alpha = 0.5 has a sharp peak "
       "of height 0.64, the Cauchy density for alpha = 1 a peak of 0.32, and the ones for alpha = 1.5 and 2 lower, "
       "rounder peaks. (b) Two falling curves of log10 of the tail against log10 x from 0 to 2, each close to a "
       "dashed straight line of slope -1 and -1.5, and a normal tail that drops off the bottom near log10 x = 0.7.")


@figure("p3-lind-stable", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def stable(a, b):
    a.axes(-4, 4, 0, 0.68, xlabel="x", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.2, 0.4, 0.6],
           origin=(-4, 0), over=0.03)
    cols = ("series1", "series2", "series3", "series4")
    for al, col in zip(ALPHAS, cols):
        a.curve([(float(x), f) for x, f in zip(XS, DENS[al])], color=col, width=0.8)
    a.label((0.15, 0.6), r"\alpha = 0.5", pos="right", size="footnotesize", color="series1")
    a.label((-1.3, 0.115), r"1", pos="below left", size="footnotesize", color="series2", halo=True)
    a.label((1.25, 0.2), r"1.5", pos="right", size="footnotesize", color="series3")
    a.label((-0.6, 0.29), r"2", pos="left", size="footnotesize", color="series4")
    a.caption = "densities"
    b.axes(0, 2.1, -4, 0, xlabel=r"\log_{10} x", ylabel="", xticks=[1, 2], yticks=[-3, -2, -1],
           origin=(0, -4), over=0.1)
    for al, col in ((1.0, "series2"), (1.5, "series3")):
        c = math.log10(const(al))
        b.segment((0, c), (2.1, c - al * 2.1), color=col, dash="dashed")
        b.curve([(float(u), v) for u, v in zip(LX, TAIL[al])], color=col, width=0.9)
    b.curve(NORMAL, color="series4", width=0.9)
    b.label((1.6, TAIL[1.0][32]), r"\alpha = 1", pos="above right", size="footnotesize", color="series2")
    b.label((1.5, TAIL[1.5][30]), r"\alpha = 1.5", pos="above right", size="footnotesize", color="series3")
    b.label((0.72, -3.5), r"\alpha = 2", pos="right", size="footnotesize", color="series4")
    b.caption = r"$\log_{10} \mathbb{P}(X > x)$"
