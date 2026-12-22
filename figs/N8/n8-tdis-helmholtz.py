"""N8, Chapter 8, fig:tdis-helmholtz. The kernels of 1 - Laplacian and of -Laplacian on R^3.

The curves are e^(-r)/(4 pi r) and 1/(4 pi r) for r = |x| up to 3, cut at the height 0.4. At r = 1 their values are
0.0293 and 0.0796. The program checks these and, by a second difference, that r times the first kernel solves
w'' = w, which is u = Laplace u away from 0.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def e1(r):
    return math.exp(-r) / (4 * PI * r)


def newton(r):
    return 1 / (4 * PI * r)


assert round(e1(1), 4) == 0.0293 and round(newton(1), 4) == 0.0796
H = 1e-3
assert abs(((1 + H) * e1(1 + H) - 2 * e1(1) + (1 - H) * e1(1 - H)) / H ** 2 - e1(1)) < 1e-6
R0 = 1 / (4 * PI * 0.4)
lo, hi = 0.05, 1.0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if e1(mid) > 0.4 else (lo, mid)
R1 = lo

ALT = ("Two decreasing curves for r between 0 and 3 that both rise without bound at 0. The solid curve has the value "
       "0.0293 at r = 1 and is close to 0 at r = 3. The dashed curve lies above it, with the value 0.0796 at r = 1.")


@figure("n8-tdis-helmholtz", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def helmholtz(c):
    c.axes(0, 3, 0, 0.42, xlabel="r", ylabel="", xticks=[1, 2, 3], yticks=[0.1, 0.2, 0.3, 0.4], over=0.12)
    c.function(newton, R0, 3, n=300, color="ink", dash="dashed", width=1.1)
    c.function(e1, R1, 3, n=300, color="accent", width=1.2)
    c.point((1, e1(1)), color="accent")
    c.point((1, newton(1)))
    c.label((0.42, 0.205), r"\frac{1}{4\pi r}", pos="right")
    c.label((0.25, 0.06), r"\frac{e^{-r}}{4\pi r}", pos="center", size="footnotesize", color="accent")
