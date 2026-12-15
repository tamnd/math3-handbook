"""P1, Chapter 9, fig:gf-pgf-curve. Poisson pgfs on [0, 1], and the tangent at 1.

Panel (a): G(s) = exp(lam (s - 1)) for lam = 0.5, 1, 2, with the diagonal y = s dashed. The program finds the fixed
point of the curve for lam = 2 below 1 by bisection and checks that it is near 0.2032. Panel (b): the pgf for lam = 2
with its tangent 1 + 2 (s - 1) at s = 1; the program checks that the slope G'(1) is the mean 2.
"""

import math

from mhb.figlib import FULL, figure, style


def G(lam):
    return lambda s: math.exp(lam * (s - 1))


def fixed_point(lam):
    lo, hi = 0.0, 0.9  # G(s) - s changes sign once on [0, 0.9] for lam = 2
    for _ in range(60):
        mid = (lo + hi) / 2
        if G(lam)(mid) - mid > 0:
            lo = mid
        else:
            hi = mid
    return lo


Q2 = fixed_point(2)
assert abs(Q2 - 0.2032) < 1e-4
h = 1e-6
assert abs((G(2)(1) - G(2)(1 - h)) / h - 2) < 1e-4

ALT = ("Two panels. (a) Three increasing convex curves on the unit square end at the top right corner, starting at "
       "the heights 0.61, 0.37 and 0.14. The dashed diagonal crosses the lowest curve at about 0.2. (b) One curve "
       "with a straight tangent line at the corner, of slope 2.")


@figure("p1-pgf-curve", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def pgf_curve(a, b):
    a.axes(0, 1.05, 0, 1.05, xlabel="s", ylabel="", xticks=[0.5, 1], yticks=[1], origin=(0, 0))
    a.segment((0, 0), (1, 1), color="muted", width=style.GRID, dash="dashed")
    for lam, col in ((0.5, "muted"), (1, "muted"), (2, "accent")):
        a.function(G(lam), 0, 1, color=col, width=style.CURVE if col == "accent" else style.VECTOR)
        a.label((0.15, G(lam)(0.15)), rf"\lambda = {lam:g}", pos="above" if lam < 2 else "below right",
                size="scriptsize", color=col)
    a.point((Q2, Q2), color="accent", r=1.5)
    a.point((1, 1), r=1.5)
    a.caption = r"$e^{\lambda(s - 1)}$"
    b.axes(0, 1.05, 0, 1.05, xlabel="s", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1], origin=(0, 0))
    b.function(G(2), 0, 1, color="accent", width=style.CURVE)
    b.segment((0.5, 0), (1.025, 1.05), color="ink", width=style.VECTOR)
    b.label((0.62, 0.24), r"1 + 2(s - 1)", pos="right", size="scriptsize")
    b.point((1, 1), r=1.5)
    b.caption = r"the slope at 1 is $G'(1) = 2$"
