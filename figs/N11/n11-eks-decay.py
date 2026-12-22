"""N11, Chapter 10, fig:eks-decay. The measure of {u > t} in Q_1 for three positive supersolutions in the plane.

A has the eigenvalue 1 on x and k across x, and u = (|x|^2 + d^2)^(-(k-1)/2) with d = 0.001. The program checks that
A : D^2 u <= 0, and that the measure falls like t^(-2/(k-1)).
"""

import math

from mhb.figlib import FULL, figure

DELTA = 1e-3


def value(k, r):
    return (r * r + DELTA ** 2) ** (-(k - 1) / 2)


for KK in (2, 3, 5):
    for m in range(-40, 0):
        r = 10 ** (m / 10)
        s, e = r * r + DELTA ** 2, -(KK - 1) / 2
        g1, g2 = e * s ** (e - 1), e * (e - 1) * s ** (e - 2)       # u = g(r^2): u'' = 4 r^2 g2 + 2 g1, u'/r = 2 g1
        assert 4 * r * r * g2 + 2 * g1 + KK * 2 * g1 <= 1e-12 * abs(g1)


def area(rho):
    """The area of the disk of radius rho inside the unit square with the same center."""
    if rho <= 0.5:
        return math.pi * rho * rho
    if rho >= math.sqrt(0.5):
        return 1.0
    a = math.acos(0.5 / rho)
    return math.pi * rho * rho - 4 * (rho * rho * a - 0.5 * math.sqrt(rho * rho - 0.25))


def measure(k, t):
    s = t ** (-2 / (k - 1)) - DELTA ** 2
    return area(math.sqrt(s)) if s > 0 else 0.0


for KK, E in ((2, 2), (3, 1), (5, 0.5)):
    m1, m2 = measure(KK, 20), measure(KK, 100)
    assert abs(math.log(m1 / m2) / math.log(5) - E) < 0.01

ALT = ("Three falling curves on logarithmic scales, for k = 2, 3 and 5. Each is flat at height 1 near t = 1 and then "
       "a straight line. The line for k = 2 is the steepest and the line for k = 5 the least steep.")


@figure("n11-eks-decay", size=(FULL * 0.8, 2.2), aspect="auto", alt=ALT)
def draw(c):
    lg = math.log10
    c.axes(0, 4, -4, 0.2, xlabel="t", ylabel=r"|\{u > t\} \cap Q_1|", origin=(0, -4), xticks=[0, 1, 2, 3, 4],
           xticklabels=["1", "10", "10^2", "10^3", "10^4"], yticks=[-4, -3, -2, -1, 0],
           yticklabels=["10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}", "1"], over=0.2)
    for k, colour, dash in ((2, "ink", "solid"), (3, "accent", "solid"), (5, "ink", "dashed")):
        pts = [(i / 100, lg(measure(k, 10 ** (i / 100)))) for i in range(401) if measure(k, 10 ** (i / 100)) >= 1e-4]
        c.path(pts, color=colour, width=1.4, dash=dash)
        x = {2: 1.35, 3: 2.4, 5: 3.0}[k]
        c.label((x, lg(measure(k, 10 ** x))), f"k = {k}", pos="above right", size="footnotesize")
