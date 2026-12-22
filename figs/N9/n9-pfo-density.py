"""N9, Chapter 2, fig:pfo-density. A density carried by the compressing flow of b(x) = -x.

rho(x, t) = e^t rho_0(e^t x) with rho_0(x) = e^{-x^2}, at t = 0, 0.5 and 1. The particles that start in [-1, 1] are at the
time t in [-e^{-t}, e^{-t}]. The program asserts that their mass is 1.4936 at each of the three times, by Simpson's rule.
"""

import math

from mhb.figlib import FULL, figure


def rho(x, t):
    return math.exp(t) * math.exp(-(math.exp(t) * x) ** 2)


def simpson(f, a, b, n=400):
    h = (b - a) / n
    return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(a + i * h) for i in range(n + 1))


TIMES = (0, 0.5, 1)
for t in TIMES:
    e = math.exp(-t)
    assert abs(simpson(lambda x: rho(x, t), -e, e) - 1.4936) < 1e-4
    assert abs(simpson(lambda x: rho(x, t), -e, e) - math.sqrt(math.pi) * math.erf(1)) < 1e-9

ALT = ("Three panels, for t = 0, 0.5 and 1, with a bell-shaped density over the x axis. From panel to panel the density "
       "becomes higher and narrower. The shaded part lies over the interval from -1 to 1 at t = 0, and over shorter "
       "intervals later.")


@figure("n9-pfo-density", size=(FULL * 0.9, 1.9), panels=3, aspect="auto", alt=ALT)
def density(*panels):
    for c, t in zip(panels, TIMES):
        e = math.exp(-t)
        pts = [(-e + 2 * e * i / 100, rho(-e + 2 * e * i / 100, t)) for i in range(101)]
        c.region([(-e, 0), *pts, (e, 0)], color="series1", k=0.7)
        c.axes(-2.1, 2.3, 0, 3, xlabel="x", ylabel=r"\rho", xticks=[-1, 0, 1], yticks=[1, 2], over=0.2, origin=(-2.1, 0), zero="")
        c.function(lambda x: rho(x, t), -2.1, 2.1, n=300, color="series1", width=1.1)
        c.caption = f"$t = {t:g}$"
