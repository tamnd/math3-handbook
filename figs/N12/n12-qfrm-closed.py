"""N12, Chapter 6, fig:qfrm-closed. A closed form is lower semicontinuous, and the point form is not.

(a) q(u) = int_0^1 |u'|^2 and u_n = sin(pi x) + sin(n pi x) / n: q(u_n) = pi^2 for n >= 2, and the L^2 limit
sin(pi x) has q = pi^2 / 2. (b) q(u) = |u(0)|^2 and u_n = (1 - exp(-n^2 x^2)) exp(-x^2): q(u_n) = 0, and the L^2
limit exp(-x^2) has q = 1. The program checks the values of q(u_n) by quadrature and the L^2 convergence.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

NS = list(range(2, 13))
X = np.linspace(0, 1, 20001)
DX = X[1] - X[0]


def trap(y, dx):
    return float(dx * (y.sum() - (y[0] + y[-1]) / 2))


for n in NS:
    du = math.pi * np.cos(math.pi * X) + math.pi * np.cos(n * math.pi * X)
    assert abs(trap(du * du, DX) - math.pi**2) < 1e-6
    assert abs(trap((np.sin(n * math.pi * X) / n) ** 2, DX) - 0.5 / n**2) < 1e-8
assert abs(trap((math.pi * np.cos(math.pi * X)) ** 2, DX) - math.pi**2 / 2) < 1e-6
XR = np.linspace(-12, 12, 240001)
for n in NS:
    un = (1 - np.exp(-n * n * XR * XR)) * np.exp(-XR * XR)
    assert un[120000] == 0.0
    err = trap((un - np.exp(-XR * XR)) ** 2, XR[1] - XR[0])
    assert abs(err - math.sqrt(math.pi / (2 * (n * n + 1)))) < 1e-6          # tends to 0 like 1/n

ALT = ("Two panels with n from 2 to 12 across. (a) Dots at the height pi squared for every n, and at the right end "
       "a separate hollow mark at the lower height pi squared over 2, the value of the limit. (b) Dots at the height "
       "0 for every n, and at the right end a hollow mark at the height 1, the value of the limit, above the dots.")


def panel(c, vals, limit, ymax, yticks, yticklabels):
    c.axes(0, 14.5, 0, ymax, xlabel="n", ylabel="", xticks=[2, 4, 6, 8, 10, 12], yticks=yticks,
           yticklabels=yticklabels, over=0.4 * ymax / 10 + 0.3)
    for n, v in zip(NS, vals):
        c.point((n, v), color="accent", r=1.6)
    c.helper((13.8, 0), (13.8, limit))
    c.point((13.8, limit), color="ink", hollow=True, r=2.2)
    c.label((13.8, limit), r"q(u)", pos="above", size="scriptsize", gap=4)


@figure("n12-qfrm-closed", size=(FULL, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def closed(a, b):
    p2 = math.pi**2
    panel(a, [p2] * len(NS), p2 / 2, 11.5, [p2 / 2, p2], [r"\pi^2/2", r"\pi^2"])
    a.caption = r"$\int |u'|^2$, closed"
    panel(b, [0.0] * len(NS), 1.0, 1.25, [0.5, 1], [r"0.5", r"1"])
    b.caption = r"$|u(0)|^2$, not closable"
