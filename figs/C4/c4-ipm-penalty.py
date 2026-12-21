"""C4, Chapter 9, fig:ipm-penalty. The quadratic penalty P(x, y) = x^2 + y^2 + (rho/2)(x + y - 1)^2 of the problem
min x^2 + y^2 subject to x + y = 1, for rho = 1, 10 and 100.

The Hessian of P is 2I + rho 11^T, with the eigenvalue 2 + 2 rho along (1, 1) and 2 along (1, -1), so the condition
number is 1 + rho. The minimizer is x = y = rho/(2 + 2 rho): 1/4, 5/11 = 0.4545 and 50/101 against the solution
1/2 (TestPenaltyExample). The level curves P = P* + d for d = 0.02, 0.08 and 0.2 are ellipses with the half axes
sqrt(2d/(2 + 2rho)) across the line and sqrt(d) along it; the program checks that the points it draws have these
values of P and that the gradient vanishes at the minimizer."""

import math

from mhb.figlib import FULL, figure

RHOS = (1, 10, 100)
DS = (0.02, 0.08, 0.2)


def P(rho, x, y):
    return x * x + y * y + rho / 2 * (x + y - 1) ** 2


def ellipse(rho, d, n=120):
    t = rho / (2 + 2 * rho)
    a, b = math.sqrt(2 * d / (2 + 2 * rho)), math.sqrt(d)  # across the line and along it
    u, v = (1 / math.sqrt(2), 1 / math.sqrt(2)), (1 / math.sqrt(2), -1 / math.sqrt(2))
    pts = []
    for k in range(n + 1):
        th = 2 * math.pi * k / n
        p, q = a * math.cos(th), b * math.sin(th)
        pts.append((t + p * u[0] + q * v[0], t + p * u[1] + q * v[1]))
    return pts


for rho in RHOS:
    t = rho / (2 + 2 * rho)
    assert abs(2 * t + rho * (2 * t - 1)) < 1e-15                 # the gradient vanishes at (t, t)
    lam = (2 + 2 * rho, 2)
    assert lam[0] / lam[1] == 1 + rho
    for d in DS:
        assert all(abs(P(rho, x, y) - P(rho, t, t) - d) < 1e-12 for x, y in ellipse(rho, d))
assert abs(10 / 22 - 0.4545) < 1e-4

ALT = ("Three panels, for rho = 1, 10 and 100, each with the line x + y = 1 in grey and the solution (1/2, 1/2) "
       "marked on it. In each panel three nested accent ellipses are the level curves of the penalty function around its "
       "minimizer, a black dot. For rho = 1 the ellipses are wide and the minimizer sits at (1/4, 1/4). As rho "
       "grows the ellipses become long and thin along the line and the minimizer moves up to (1/2, 1/2).")


@figure("c4-ipm-penalty", size=(FULL, 2.0), panels=3, alt=ALT)
def penalty(*cs):
    for c, rho in zip(cs, RHOS):
        c.view(-0.4, 1.2, -0.4, 1.2)
        c.axes(-0.3, 1.1, -0.3, 1.1, xlabel="x", ylabel="y", xticks=[1], yticks=[1], over=0.1,
               zero="")
        c.curve([(0, 1), (1, 0)], color="muted", width=0.6)
        for d in DS:
            c.curve(ellipse(rho, d), color="accent", width=0.7)
        t = rho / (2 + 2 * rho)
        c.point((0.5, 0.5), hollow=True)
        c.point((t, t), color="ink")
        c.caption = rf"$\rho = {rho}$"
