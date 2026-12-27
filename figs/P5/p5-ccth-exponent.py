"""P5, Chapter 9, fig:ccth-exponent. The random coding exponent of the symmetric channel with the noise 0.1.

E0(rho) = rho - (1 + rho) log(p^s + (1 - p)^s) with s = 1/(1 + rho). Up to the critical rate, the slope of E0 at
rho = 1, the exponent is E0(1) - R. Above it the parameter rho in (0, 1) gives the rate E0'(rho) and the exponent
E0(rho) - rho E0'(rho). The program checks this against the largest value over a fine grid.
"""

import numpy as np

from mhb.figlib import FULL, figure

P = 0.1


def e0(r):
    s = 1 / (1 + r)
    return r - (1 + r) * np.log2(P**s + (1 - P)**s)


def slope(r):
    s = 1 / (1 + r)
    q = P**s / (P**s + (1 - P)**s)
    return 1 + q * np.log2(q) + (1 - q) * np.log2(1 - q)


C, CRITICAL, TOP = slope(0.0), slope(1.0), e0(1.0)
assert np.allclose([C, CRITICAL, TOP], [0.531, 0.189, 0.322], atol=5e-4)
RHO = np.linspace(1, 0, 60)
BEND = [(slope(r), e0(r) - r * slope(r)) for r in RHO]
GRID = np.linspace(0, 1, 20001)
assert np.allclose([y for _, y in BEND], [np.max(e0(GRID) - GRID * x) for x, _ in BEND], atol=1e-7)
assert np.allclose(BEND[0], (CRITICAL, TOP - CRITICAL))

ALT = ("A graph with the rate from 0 to 0.55 on the horizontal axis. A straight line falls from 0.322 at the rate 0 to "
       "0.133 at the rate 0.189, where a dot marks its end. From there a curve continues, flatter and flatter, and "
       "touches the axis at 0.531.")


@figure("p5-ccth-exponent", size=(FULL, 2.4), aspect="auto", alt=ALT)
def exponent(c):
    c.axes(0, 0.56, 0, 0.35, xlabel="R", ylabel="E_r(R)", xticks=[0.1, CRITICAL, 0.3, 0.4, C],
           xticklabels=["0.1", "0.189", "0.3", "0.4", "0.531"], yticks=[0.1, 0.2, 0.3], origin=(0, 0), over=0.025,
           zero="")
    c.segment((CRITICAL, 0), (CRITICAL, TOP - CRITICAL), color="muted", width=0.7, dash="dashed")
    c.segment((0, TOP), (CRITICAL, TOP - CRITICAL), color="accent", width=1.3)
    c.curve(BEND)
    c.point((CRITICAL, TOP - CRITICAL), color="accent", r=2)
    c.label((0.09, TOP - 0.09), "0.322 - R", pos="above right", size="footnotesize", gap=4)
