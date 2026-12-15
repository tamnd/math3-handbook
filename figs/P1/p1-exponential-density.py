"""P1, Chapter 6, fig:cl-exponential. Exponential densities, and the exponential law as a limit of geometric laws.

Panel (a): the densities lam e^{-lam t} for lam = 0.5, 1 and 2. Panel (b): the tails P(G_n / n > t) of a geometric
variable G_n with p = 1/n, scaled by 1/n, for n = 3 and n = 12, as step functions, against the limit e^{-t}. The program
checks the tails at the steps, (1 - 1/n)^{floor(nt)}, and that the largest gap to e^{-t} on [0, 4] shrinks with n.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

RATES = (0.5, 1.0, 2.0)


def tail(n, t):
    return (1 - 1 / n) ** math.floor(n * t + 1e-12)


T = np.linspace(0, 4, 4001)
gap = {n: max(abs(tail(n, t) - math.exp(-t)) for t in T) for n in (3, 12, 48)}
assert gap[3] > gap[12] > gap[48] and gap[12] < 0.1

ALT = ("Two panels. (a) Three decaying curves that start at the heights 2, 1 and one half on the vertical axis; the "
       "one that starts higher decays faster. (b) Two staircases that fall from 1 and follow the smooth curve e to "
       "the minus t; the staircase with the small steps lies closer to the curve.")


@figure("p1-exponential-density", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def expo(a, b):
    styles = {0.5: dict(color="muted", width=style.VECTOR), 1.0: dict(color="accent", width=style.VECTOR,
              dash="dashed"), 2.0: dict(color="accent", width=style.CURVE)}
    for lam in RATES:
        a.function(lambda t, lam=lam: lam * math.exp(-lam * t), 0, 4, **styles[lam])
    a.label((0.55, 2 * math.exp(-1.1)), r"\lambda = 2", pos="right", size="scriptsize")
    a.label((1.3, math.exp(-1.3)), r"\lambda = 1", pos="above right", size="scriptsize")
    a.label((3.0, 0.5 * math.exp(-1.5)), r"\lambda = \tfrac12", pos="above right", size="scriptsize")
    a.axes(0, 4, 0, 2.1, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1, 1.5, 2], zero="0")
    a.caption = r"the density $\lambda e^{-\lambda t}$"
    b.function(lambda t: math.exp(-t), 0, 4, color="accent", width=style.CURVE)
    for n, kw in ((3, dict(color="muted", width=style.VECTOR)), (12, dict(color="ink", width=style.CONSTR))):
        pts = []
        for j in range(4 * n):
            y = (1 - 1 / n) ** j
            pts += [(j / n, y), ((j + 1) / n, y)]
        b.polyline(pts, **kw)
    b.label((1.5, math.exp(-1.5)), r"e^{-t}", pos="above right", size="scriptsize")
    b.label((2 / 3, (2 / 3) ** 2), r"n = 3", pos="below left", size="scriptsize")
    b.axes(0, 4, 0, 1.1, xlabel="t", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1], zero="0")
    b.caption = r"$\mathbb{P}(G_n / n > t)$ for $n = 3, 12$"
